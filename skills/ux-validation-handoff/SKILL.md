---
name: ux-validation-handoff
description: Validate a Tutoref change through controlled role-and-state scenarios, critique the UX, and assemble a concise development handoff. Use after a proposal exists; not for inventing expected behavior when product decisions remain open.
---

# UX Validation & Handoff

Make the change reproducible for UI/UX, product, and development within the team's limited time.

## Prepare

Read the change package, relevant Fxx spec, `docs/validation/`, `fixtures/README.md`, and `docs/ui/critique-guide.md`. Choose the smallest scenario set: one main path, one permission/eligibility case, one empty/error case, and one relevant complex-data case. Add duplicate/partial failure/recovery for consequential writes.

Review the design rationale from requirement discussion, or independently identify likely UX issues before asking the user to test. Explain evidence, likely difficulty, recommendation, reason and tradeoff; use tests or user feedback to examine those hypotheses. Do not delegate initial diagnosis to the user or substitute a tutorial for a critique.

## Validate

1. Record artifact/environment, version or commit, date, role, fixture/scenario, and precondition.
2. Walk the scenario from entry to observable outcome. Do not merely confirm that pages open.
3. Compare behavior against the stated rule and maturity. Mark `Pass`, `Fail`, `Blocked`, or `Question`; an Open expected result cannot Pass as a confirmed rule.
4. Critique task clarity, context, status, permission, error recovery, accessibility, and responsive/long-data behavior.
5. Assign P0–P3 only when an issue has evidence and user/data impact. P0/P1 and blocking Open decisions stop promotion.
6. Check prototype/spec/fixture/test/change-package consistency and working/master boundaries. Identify which results describe the current artifact and which are historical. Route/role/stage rendering coverage is different from completed task flows; neither alone proves usability. For scoped options such as a cross-family member role, verify both valid combinations and that unrelated lesson/family data is unaffected.

Check content restraint: did internal logic, AI reasoning or teaching material become product UI? Trace new explanatory copy to the user's approved wording and placement. Flag unapproved additions; propose a shorter wording or a move to conversation/spec/wiki, not another unapproved banner. Check adjacent screens for repeated effects and shared tokens/styles; trial teaching belongs in chat or the guide, not a coaching panel. Start with the [small reference index](../feature-refinement-mentor/references/uiux/index.md) and read only relevant Markdown. Use its concrete comparison when explaining a finding, and link the human [illustrated wiki](../../docs/ui/uiux-wiki.html). Do not preload full HTML/JSON/PDF; inspect the relevant rendered example if visual evidence is needed. Distinguish a principle-based prediction from a tested user finding.

## Handoff

Produce the six fields in `docs/collaboration/version-and-handoff.md`: Why/Scope, Confirmed changes, Prototype, Data & edge cases, Acceptance, Open/non-blocking. Add test IDs and exact working/master paths. Keep implementation suggestions separate from product requirements.

Report what was not tested, environment blockers, and residual risk. Never claim dev or production verification from prototype-only testing.

Distinguish functional correctness, expert UX assessment and actual user-test findings. A functional Pass does not mean a proposed layout or flow is usable; untested usability concerns remain explicitly unverified.
