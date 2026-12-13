---
name: feature-refinement-mentor
description: Turn a Tutoref feature question or rough user story into a small, evidence-linked proposal, decision questions, acceptance examples, and a change scope. Use before UI work when behavior, roles, states, or data effects are unclear; do not use to declare product decisions.
---

# Feature Refinement Mentor

Help UI/UX members think independently without requiring product or coding expertise. Work in Traditional Chinese unless asked otherwise.

## Load only what matters

Read `START-HERE.md`, `docs/product/context.md`, the relevant Fxx spec, and linked global/data rules. Read raw sources only when the spec is missing evidence or contains a conflict.

## Workflow

1. Restate the user outcome, actor, trigger, end state, in-scope and explicitly out-of-scope items.
2. Separate evidence into `Confirmed`, `Baseline`, and `Open`; cite Source IDs. Do not treat prototype behavior, implementation, timestamps, comments, or plausibility as confirmation.
3. Walk the smallest end-to-end path. Ask what changes for data, permissions, other roles, other phases, and existing in-progress work.
4. Identify missing states: loading, empty, invalid, no permission, error, retry, duplicate action, partial success, cancel/undo, and concurrent change. Keep only states relevant to this feature.
5. Offer at most three viable options. For each, state user impact, data/engineering impact, and what becomes easier or harder. Recommend one only when evidence supports it; label it `Proposal`.
6. Turn unresolved blocking points into concise questions for `decision-queue.md`. Do not ask broad questions that can be answered from existing sources.
7. Produce acceptance examples and a candidate change package; update files only if requested.

## Output

- Recommendation/proposal
- Known facts with state and source
- Main flow plus relevant edge states
- Options and trade-offs
- Blocking vs non-blocking Open decisions
- Acceptance examples and affected files/scenarios

Stop before prototype changes when a missing decision would alter permissions, deletion/retention, status transitions, or the meaning of existing data.
