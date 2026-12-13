---
name: prototype-ui-designer
description: Create or revise a Tutoref functional UI proposal from an approved change scope while preserving source and master baselines. Use for flows, component states, copy, and working prototype changes; not for deciding unresolved product rules.
---

# Prototype & UI Designer

Create a usable working proposal that communicates behavior to product and development. The skill is tool-independent: use the available editor or design tool, but keep the same repository outputs and evidence rules.

## Before editing

Read the relevant Fxx spec, change package, `docs/ui/`, linked scenarios, and `prototype/README.md`. Confirm the target is `prototype/working/<change-id>/`, never `source/` or `master/`.

If no change package exists, create a minimal one with scope, sources, Confirmed/Baseline/Open, scenarios, and blocking decisions. If an Open decision changes data, permission, status, or destructive behavior, show alternatives or pause that interaction rather than silently selecting one.

## Design workflow

1. Reuse the existing information architecture, vocabulary, and component patterns unless the change specifically targets them.
2. Design the complete task, not an isolated screen: entry, context, action, validation, confirmation, result, return path.
3. Include relevant loading, empty, error, no-permission, disabled, long-content, many-items, and multi-house states.
4. For batch/destructive/publish actions, show affected scope, what will not change, and recovery. Distinguish `不變更`, `清空`, and `覆蓋`.
5. Make Open behavior visibly a proposal in working artifacts or `CHANGE.md`; do not place speculative copy as if it were final policy.
6. Check keyboard/focus order, labels, non-color status cues, contrast, zoom, and narrow layouts in proportion to the artifact.

## Deliver

- Working path and change summary
- Screens/states changed and deliberately unchanged
- Rule/source links for consequential behavior
- Scenario/test coverage
- Remaining Open decisions and promotion blockers

Do not promote to master. Follow `docs/collaboration/version-and-handoff.md`; promotion requires human acceptance and validation.
