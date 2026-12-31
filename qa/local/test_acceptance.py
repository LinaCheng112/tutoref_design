"""Confirmed expectations against the isolated local Django build."""

from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta
from threading import Barrier
from uuid import uuid4
import pytest
from django.db import connections
from django.utils import timezone
from features.organization.services import start_new_term
from features.review.models import (
    Announcement,
    AuditLog,
    FinalDecision,
    FinalRevision,
    ReviewJob,
    ReviewStageSchedule,
    ResultPublication,
    SubmissionSnapshot,
)
from features.review.services import decision_service as decisions
from tests.review.workflow_helpers import finish_initial_round, open_final_round
from tests.review.test_t6_remedial_and_audit import remedial_ready_job  # noqa: F401
from tests.review.test_t5_final_review_flow import final_job, _submit_final  # noqa: F401

pytestmark = pytest.mark.django_db
base = "/api/v2/review/"


def send(client, path, data=None, method="post"):
    return getattr(client, method)(
        base + path, data or {}, content_type="application/json"
    )


def url(job, action):
    return f"jobs/{job.id}/{action}"


def publication(org, jobs):
    return dict(
        term_id=str(org.term.id), job_ids=[str(j.id) for j in jobs], stage="initial"
    )


def unlock(client, job):
    return send(client, url(job, "decision/unlock"), {"reason": "QA correction"})


def schedule(org, client_for, offsets):
    now = timezone.now().replace(second=0, microsecond=0)
    times = [(now + timedelta(days=n)).isoformat() for n in offsets]
    items = [
        dict(
            stage=stage, submission_due_at=times[i * 2], review_due_at=times[i * 2 + 1]
        )
        for i, stage in enumerate(["initial", "final"])
    ]
    return send(
        client_for("leader"),
        "schedules",
        dict(term_id=str(org.term.id), items=items, confirm_close=True),
        "put",
    )


def submit(org, client_for, plan, stage, number=1):
    return send(
        client_for("parent"),
        "family-submissions",
        dict(
            term_id=str(org.term.id),
            family_id=str(plan.family_id),
            plan_ids=[str(plan.id)],
            stage=stage,
            round_no=number,
        ),
    )


def test_unpublished_cannot_start(org, published_jobs, client_for):
    finish_initial_round(org)
    remedial_ready_job = published_jobs[0]
    decisions.unlock(job=remedial_ready_job, user=org.leader, reason="QA")
    decisions.set_decision(
        job=remedial_ready_job, decision="remedial", reason="", user=org.leader
    )
    decisions.batch(job_ids=[remedial_ready_job.id], decision=None, user=org.leader)
    r = send(client_for("leader"), url(remedial_ready_job, "remedial"))
    assert (
        r.status_code in (400, 403, 404, 409)
        and not ReviewJob.objects.filter(round_no=2).exists()
    )


def test_source_frozen_after_next_round(
    org, published_jobs, remedial_ready_job, client_for
):
    assert (
        send(client_for("leader"), url(remedial_ready_job, "remedial")).status_code
        == 200
    )
    r = unlock(client_for("staff"), remedial_ready_job)
    assert (
        r.status_code in (400, 403, 404, 409)
        and FinalDecision.objects.get(review_job=remedial_ready_job).result_state
        == "locked"
    )


def test_second_submission(org, published_jobs, remedial_ready_job, client_for):
    assert schedule(org, client_for, [1, 2, 3, 4]).status_code == 200
    assert (
        send(client_for("leader"), url(remedial_ready_job, "remedial")).status_code
        == 200
    )
    plan = remedial_ready_job.teaching_plan
    r = submit(org, client_for, plan, "initial", 2)
    assert r.status_code == 200, r.content
    assert SubmissionSnapshot.objects.filter(teaching_plan=plan).count() == 2


def test_pending_remedial_not_final(
    org, published_jobs, remedial_ready_job, client_for
):
    assert schedule(org, client_for, [1, 2, 3, 4]).status_code == 200
    plan = remedial_ready_job.teaching_plan
    FinalRevision(
        teaching_plan=plan,
        sheet_url=plan.sheet_pdf,
        slide_url="https://example.test/slide",
    ).save(org.writer)
    r = submit(org, client_for, plan, "final")
    assert (
        r.status_code in (400, 403, 404, 409)
        and not ReviewJob.objects.filter(job_type="final_review").exists()
    )


def test_unannounced_correction_hidden(org, published_jobs, client_for):
    open_final_round(org)
    job = published_jobs[0]
    staff = client_for("staff")
    assert unlock(staff, job).status_code == 200
    assert (
        send(
            staff, url(job, "decision"), {"decision": "remedial", "reason": "QA"}, "put"
        ).status_code
        == 200
    )
    for action in ("confirm", "lock"):
        assert send(staff, url(job, "decision/" + action)).status_code == 200
    data = (
        client_for("writer")
        .get(
            base + "jobs", dict(term_id=str(org.term.id), stage="initial", author="me")
        )
        .json()
    )
    assert next(j["decision"] for j in data if j["id"] == str(job.id)) == "passed"


def test_correction_republish(org, published_jobs, client_for):
    open_final_round(org)
    job = published_jobs[0]
    staff = client_for("staff")
    assert unlock(staff, job).status_code == 200
    assert (
        send(staff, url(job, "decision"), {"decision": "remedial"}, "put").status_code
        == 200
    )
    for action in ("confirm", "lock"):
        assert send(staff, url(job, "decision/" + action)).status_code == 200
    job.refresh_from_db()
    r = staff.post(
        base + url(job, "correction"),
        {"locked_at": job.final_decision.locked_at.isoformat()},
        content_type="application/json",
        HTTP_IDEMPOTENCY_KEY=str(uuid4()),
    )
    assert r.status_code == 200, r.content
    notice = Announcement.objects.get(pk=r.json()["announcement_id"])
    assert set(notice.audience_users) == {str(org.writer.pk), str(org.parent.pk)}
    assert "通過 → 補驗" in notice.body and notice.body.endswith(
        "如有疑問，請聯絡教案組。"
    )
    assert "QA correction" not in notice.body and notice.send_email
    audit = AuditLog.objects.get(
        action="decision.correct", target_id=str(job.final_decision.pk)
    )
    assert (audit.payload["old"], audit.payload["new"], audit.payload["reason"]) == (
        "passed",
        "remedial",
        "QA correction",
    )


def test_reviewer_stays_locked(org, published_jobs, client_for):
    open_final_round(org)
    job = published_jobs[0]
    assert unlock(client_for("staff"), job).status_code == 200
    assert AuditLog.objects.filter(
        action="decision.unlock", payload__reason="QA correction"
    ).exists()
    r = send(
        client_for("reviewer"),
        url(job, "initial-submission"),
        dict(overall_comment="changed after unlock"),
    )
    assert r.status_code in (400, 403, 404, 409)


def test_invalid_reason_and_writer(org, published_jobs, client_for):
    open_final_round(org)
    job = published_jobs[0]
    assert (
        send(
            client_for("staff"), url(job, "decision/unlock"), {"reason": " "}
        ).status_code
        == 400
    )
    writer = client_for("writer")
    for action in ("decision/lock", "decision/unlock", "remedial"):
        assert send(writer, url(job, action), {"reason": "QA"}).status_code == 403
    assert (
        writer.get(base + "audit-logs", {"term_id": str(org.term.id)}).status_code
        == 403
    )
    assert not AuditLog.objects.filter(action="decision.unlock").exists()


@pytest.mark.parametrize("kind", ["incomplete", "reversed"])
def test_schedule_atomic(org, client_for, kind):
    assert schedule(org, client_for, [1, 2, 3, 4]).status_code == 200

    def times():
        return list(
            ReviewStageSchedule.objects.order_by("stage").values_list(
                "submission_due_at", "review_due_at"
            )
        )

    before = times()
    if kind == "incomplete":
        r = send(
            client_for("leader"),
            "schedules",
            dict(term_id=str(org.term.id), items=[{"stage": "initial"}]),
            "put",
        )
    else:
        r = schedule(org, client_for, [2, 1, 3, 4])
    assert times() == before, r.content


def test_late_initial(org, make_plan, client_for):
    plan = make_plan("Initial deadline")
    assert schedule(org, client_for, [-1, 1, 2, 3]).status_code == 200
    r = submit(org, client_for, plan, "initial")
    assert (
        r.status_code in (400, 403, 404, 409)
        and not SubmissionSnapshot.objects.exists()
    )


def test_late_final(org, published_jobs, client_for):
    open_final_round(org)
    assert schedule(org, client_for, [-3, -2, -1, 1]).status_code == 200
    r = submit(org, client_for, published_jobs[0].teaching_plan, "final")
    assert (
        r.status_code in (400, 403, 404, 409)
        and not SubmissionSnapshot.objects.filter(stage="final").exists()
    )


@pytest.mark.parametrize("action", ["initial-draft", "initial-submission"])
def test_late_review(org, published_jobs, client_for, action):
    assert schedule(org, client_for, [-2, -1, 1, 2]).status_code == 200
    r = send(
        client_for("reviewer"),
        url(published_jobs[0], action),
        {"overall_comment": "late"},
        "put" if action == "initial-draft" else "post",
    )
    assert r.status_code in (400, 403, 404, 409)


def test_archive(org, published_jobs, client_for, staff_user):
    open_final_round(org)
    old_ids = list(SubmissionSnapshot.objects.values_list("id", flat=True))
    staff = client_for("staff")
    new = start_new_term(source_id=org.term.pk, user=staff_user)
    org.term.refresh_from_db()
    assert org.term.is_readonly and new.is_active
    assert SubmissionSnapshot.objects.filter(id__in=old_ids).count() == len(old_ids)
    assert not ReviewJob.objects.filter(
        snapshot__family_round_submission__term=new
    ).exists()
    r = unlock(staff, published_jobs[0])
    assert (
        r.status_code in (400, 403, 404, 409)
        and FinalDecision.objects.get(review_job=published_jobs[0]).result_state
        == "locked"
    )


def test_atomic_publish(org, published_jobs, client_for):
    finish_initial_round(org)
    decisions.unlock(job=published_jobs[-1], reason="pending", user=org.leader)
    before = Announcement.objects.count()
    r = send(client_for("leader"), "results/publish", publication(org, published_jobs))
    assert (
        r.status_code == 400
        and Announcement.objects.count() == before
        and not ResultPublication.objects.exists()
    )


@pytest.mark.django_db(transaction=True)
@pytest.mark.parametrize("action", ["lock", "publish"])
def test_concurrent(org, published_jobs, client_for, action):
    finish_initial_round(org)
    job = published_jobs[0]
    if action == "lock":
        decisions.unlock(job=job, reason="QA", user=org.leader)
    clients = [client_for("leader"), client_for("staff")]
    gate = Barrier(2, timeout=8)

    def run(client):
        try:
            gate.wait()
            if action == "lock":
                return send(client, url(job, "decision/lock")).status_code
            return send(
                client, "results/publish", publication(org, published_jobs)
            ).status_code
        finally:
            connections.close_all()

    with ThreadPoolExecutor(max_workers=2) as pool:
        statuses = sorted(pool.map(run, clients))
    assert statuses in ([200, 400], [200, 409]), statuses
    if action == "publish":
        assert (
            ResultPublication.objects.count() == 2
            and ResultPublication.objects.values("announcement_id").distinct().count()
            == 1
        )
    else:
        assert FinalDecision.objects.get(review_job=job).result_state == "locked"


def test_mixed_lock(org, published_jobs):
    finish_initial_round(org)
    a, b = published_jobs
    decisions.unlock(job=a, reason="QA", user=org.leader)
    assert decisions.batch(job_ids=[a.pk, b.pk], decision=None, user=org.leader)[
        "failures"
    ]
    assert FinalDecision.objects.get(review_job=a).result_state == "confirmed"


def test_four_rounds_then_supplement(
    org, published_jobs, remedial_ready_job, client_for
):
    from features.review.services import (
        assignment_service,
        review_service,
        rubric_service,
    )
    from features.review.models import AssignmentPublication

    first = remedial_ready_job
    plan = first.teaching_plan
    passed = next(j for j in published_jobs if j.pk != first.pk)
    for p in [passed.teaching_plan, plan]:
        FinalRevision(
            teaching_plan=p,
            sheet_url=p.sheet_pdf,
            slide_url="https://example.test/slide",
        ).save(org.writer)
    assert submit(org, client_for, passed.teaching_plan, "final").status_code == 200
    original = ReviewJob.objects.get(job_type="final_review")
    v1 = first.standard.rubric_version
    rubric_service.create_version(
        kind="initial",
        rubric=v1.rubric,
        title="第二版",
        description="",
        items=[dict(category="QA", label="改版", deduction_value="1")],
        scoring=None,
        activate=True,
        user=org.leader,
    )
    assert rubric_service.get_active_version(org.term, "initial").pk != v1.pk
    previous = first
    snapshots = {first.snapshot_id}
    for n in (2, 3, 4):
        assert not ReviewJob.objects.filter(round_no=n).exists()
        assert send(client_for("leader"), url(previous, "remedial")).status_code == 200
        r = submit(org, client_for, plan, "initial", n)
        assert r.status_code == 200, r.content
        job = ReviewJob.objects.get(round_no=n)
        assert job.source_job_id == previous.pk and job.snapshot_id not in snapshots
        snapshots.add(job.snapshot_id)
        assert job.standard.rubric_version_id == v1.pk
        assert not job.public_value
        assignment_service.save_draft(
            term=org.term,
            items=[dict(job_id=job.pk, slot_label="A", reviewer_id=org.reviewer.pk)],
            user=org.leader,
        )
        assignment_service.publish(
            term=org.term,
            stage="initial",
            round_no=n,
            title="QA",
            body="",
            send_email=False,
            user=org.leader,
        )
        review_service.submit_initial(
            assignment=job.assignments.get(),
            checked_item_ids=[],
            item_reasons={},
            overall_comment="Round " + str(n),
            private_note="",
            user=org.reviewer,
        )
        value = "passed" if n == 4 else "remedial"
        decisions.set_decision(job=job, decision=value, reason="", user=org.leader)
        assert not decisions.batch(job_ids=[job.pk], decision=None, user=org.leader)[
            "failures"
        ]
        assert (
            send(
                client_for("leader"), "results/publish", publication(org, [job])
            ).status_code
            == 200
        )
        assert job.public_value == value
        previous = job
    assert AssignmentPublication.objects.filter(stage="initial").count() == 4
    assert first.public_value == "remedial"
    assert submit(org, client_for, plan, "final").status_code == 200
    assert ReviewJob.objects.filter(job_type="final_review").count() == 2
    assert ReviewJob.objects.get(pk=original.pk).snapshot_id == original.snapshot_id


def test_supplement_deadline_and_extension(org, published_jobs, client_for):
    open_final_round(org)
    a, b = published_jobs
    assert submit(org, client_for, a.teaching_plan, "final").status_code == 200
    assert schedule(org, client_for, [1, 2, 3, 4]).status_code == 200
    deadline = ReviewStageSchedule.objects.get(
        term=org.term, stage="final"
    ).submission_due_at.replace(second=0, microsecond=0)
    parent = client_for("parent")
    data = dict(
        term_id=str(org.term.pk),
        family_id=str(b.teaching_plan.family_id),
        stage="final",
        plan_ids=[str(b.teaching_plan_id)],
    )

    def attempt():
        return parent.post(
            base + "family-submissions",
            data,
            content_type="application/json",
            HTTP_X_DEVICE_TIME=deadline.isoformat(),
        )

    assert attempt().status_code == 400
    assert ReviewJob.objects.filter(job_type="final_review").count() == 1
    assert schedule(org, client_for, [1, 2, 5, 6]).status_code == 200
    assert attempt().status_code == 200
    assert ReviewJob.objects.filter(job_type="final_review").count() == 2


def test_final_published_rejects_supplement(
    org, round_jobs, final_job, reviewer_b, client_for
):
    from features.review.services import publication_service

    for reviewer in (org.reviewer, reviewer_b):
        _submit_final(org, final_job, reviewer)
    decisions.set_decision(job=final_job, decision="passed", reason="", user=org.leader)
    decisions.confirm(job=final_job, user=org.leader)
    decisions.lock(job=final_job, user=org.leader)
    publication_service.publish_final_result(
        term=org.term,
        job_ids=[final_job.pk],
        title="QA",
        body="",
        send_email=False,
        user=org.leader,
    )
    r = submit(org, client_for, round_jobs[1].teaching_plan, "final")
    assert (
        r.status_code == 400
        and ReviewJob.objects.filter(job_type="final_review").count() == 1
    )


@pytest.mark.parametrize("delta,expected", [(-1, 200), (0, 400), (1, 400)])
def test_boundary(org, published_jobs, client_for, delta, expected):
    open_final_round(org)
    assert schedule(org, client_for, [1, 2, 3, 4]).status_code == 200
    a, b = published_jobs
    assert submit(org, client_for, a.teaching_plan, "final").status_code == 200
    deadline = ReviewStageSchedule.objects.get(
        term=org.term, stage="final"
    ).submission_due_at
    data = dict(
        term_id=str(org.term.pk),
        family_id=str(b.teaching_plan.family_id),
        stage="final",
        plan_ids=[str(b.teaching_plan_id)],
    )
    r = client_for("parent").post(
        base + "family-submissions",
        data,
        content_type="application/json",
        HTTP_X_DEVICE_TIME=(deadline + timedelta(milliseconds=delta)).isoformat(),
    )
    assert r.status_code == expected
    assert ReviewJob.objects.filter(job_type="final_review").count() == (
        2 if expected == 200 else 1
    )


def test_public_feedback_and_pending_submit(org, published_jobs, client_for):
    from features.review.services import review_service

    job = published_jobs[0]
    item = job.standard.rubric_version.check_items.order_by("sort_order").first()
    for assignment in job.assignments.all():
        review_service.submit_initial(
            assignment=assignment,
            checked_item_ids=[item.pk],
            item_reasons={str(item.pk): "請修正"},
            overall_comment="意見",
            private_note="QA private",
            user=assignment.reviewer,
        )
    open_final_round(org)
    for role in ("writer", "parent"):
        r = client_for(role).get(base + "feedback-items", {"job_id": str(job.pk)})
        assert r.status_code == 200
        rows = r.json()
        assert {x["reviewer_label"] for x in rows} == {"驗收者 A", "驗收者 B"}
        assert all(
            not (set(x) & {"reviewer_name", "score", "initial_score", "private_note"})
            for x in rows
        )
        assert b"QA private" not in r.content
        assert any(x["status"] == "todo" and not x["is_reference"] for x in rows)
    assert submit(org, client_for, job.teaching_plan, "final").status_code == 200
