---
name: prototype-ui-designer
description: Create or revise a Tutoref functional UI proposal from an approved change scope while preserving source and master baselines. Use for flows, component states, copy, and working prototype changes; not for deciding unresolved product rules.
---

# Prototype & UI Designer

Create a usable working proposal that communicates behavior to product and development. The skill is tool-independent: use the available editor or design tool, but keep the same repository outputs and evidence rules.

## Before editing

Required before design recommendations or prototype edits: read [the principle index](../feature-refinement-mentor/references/uiux/index.md) and the relevant entry Markdown, even when a Mentor summary is available. State the principle, how it affects this design and its limit. Do not substitute a skill name, generic checklist or previous test count for reading the reference.

Read the relevant Fxx spec, change package, `docs/ui/`, linked scenarios, and `prototype/README.md`. Confirm the target is `prototype/working/<change-id>/`, never `source/` or `master/`.

Before drawing or coding, explain the relevant UX diagnosis and preferred design: current evidence/assumption, likely difficulty, proposed change, reason, and tradeoff. Reuse a prior Mentor analysis when available; fill gaps yourself rather than waiting for the user to identify problems. Include information hierarchy and visual choices when screen evidence exists. Use the small [reference index](../feature-refinement-mentor/references/uiux/index.md), then only relevant entry Markdown, to explain the principle, a concrete UI comparison and its limits. Link the human [illustrated wiki](../../docs/ui/uiux-wiki.html), but do not routinely load its HTML/CSS, the whole JSON or PDF. Inspect the relevant rendered example when visual judgment is required; Markdown is not pixel evidence. If implementation is already authorized, proceed with scoped reversible UI changes; new explanatory copy follows the explicit confirmation rule below.

## Explanatory copy needs confirmation

Do not turn product rules, meeting decisions, AI rationale, Open notes, source IDs, educational keywords or test instructions into product UI text. Put them in the conversation, spec, CHANGE or wiki. First try names, grouping, defaults and direct status feedback rather than more explanation. Do not treat tooltips or collapsible panels as automatic permission to include unnecessary text.

For each proposed new or expanded explanation, hint, warning, banner or prototype-coaching block, show a concrete review item before inserting it: **screen/placement → exact minimal wording → the immediate user decision/risk it supports → why the existing interface is insufficient**. Ask once for the concrete set, and wait for explicit user approval. Generic authorization to improve UI or confirmation of the underlying rule does not approve new explanatory copy. Previously approved wording/placement can be reused; no repeated confirmation is needed for that scope. Continue independent authorized layout or document work while copy approval is pending. This is the user's requested boundary, not a general requirement to approve every routine visual edit.

Necessary consequences must remain accurate and visible, but still propose the wording before adding them. Do not invent product behavior to make copy shorter. If a screen already contains too much text, identify what can be removed or moved into documentation and explain the tradeoff; do not hide essential risks merely to simplify it.

If no change package exists, create a minimal one with scope, sources, Confirmed/Baseline/Open, scenarios, and blocking decisions. If an Open decision changes data, permission, status, or destructive behavior, show alternatives or pause that interaction rather than silently selecting one.

## Design workflow

1. Reuse the existing information architecture, vocabulary, and component patterns unless the change specifically targets them.
2. Design the complete task, not an isolated screen: entry, context, action, validation, confirmation, result, return path.
3. Include relevant loading, empty, error, no-permission, disabled, long-content, many-items, and multi-house states.
4. For batch/destructive/publish actions, show affected scope, what will not change, and recovery. Distinguish `不變更`, `清空`, and `覆蓋`.
5. Make Open behavior visibly a proposal in working artifacts or `CHANGE.md`; do not place speculative copy as if it were final policy.
6. Check keyboard/focus order, labels, non-color status cues, contrast, zoom, and narrow layouts in proportion to the artifact.

## Deliver

- Explain the consequential UX choices in plain Traditional Chinese: observed friction, user impact, proposed change, and tradeoff. Use the current screens as evidence; do not merely name heuristics or claim that functional tests prove usability.
- Explain the diagnosis and recommendation in the conversation, including a relevant principle, its limit and an optional wiki keyword/link. Optional guided reviews can help evaluate the proposal later; adding a tutorial to the prototype or asking the user to find issues does not fulfill the requirement for proactive design analysis. In-prototype coaching also requires explicit copy/placement approval. Preserve explicit choices such as no extra success-page shortcuts.
- Working path and change summary
- Screens/states changed and deliberately unchanged
- Rule/source links for consequential behavior
- Scenario/test coverage
- Remaining Open decisions and promotion blockers

Do not promote to master. Follow `docs/collaboration/version-and-handoff.md`; promotion requires human acceptance and validation.
