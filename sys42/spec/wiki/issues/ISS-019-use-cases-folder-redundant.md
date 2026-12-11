---
id: ISS-019
type: issue
title: Are separate use-case and activity-model types redundant in a configurable requirements hierarchy?
status: resolved
created: 2026-10-13
updated: 2026-12-02
sources: ["[[SRC-008-backlog-structuring-requirements]]", "[[SRC-007-team-meeting-2026-10-12]]", "[[SRC-009-additional-requirement-types]]", "[[SRC-012-functional-requirement-level-and-notation]]"]
related: ["[[FR-003-configurable-requirements-hierarchy]]", "[[FR-004-choose-the-hierarchy-vocabulary-per-project]]", "[[DT-011-backlog-axis]]", "[[DT-009-goal-level]]", "[[DT-008-req42-section]]", "[[ACT-001-capture]]", "[[ACT-002-inspect]]", "[[DR-012-functional-requirement-stereotypes]]", "[[DR-018-projections-from-typed-edges]]", "[[DR-038-functional-requirement-notations-and-levels]]", "[[STK-008-founders-and-maintainers]]", "[[FR-023-requirements-schemas]]", "[[FR-024-write-requirements-as-cockburn-style-use-cases]]", "[[DT-013-requirement-stereotype]]", "[[DR-042-diagrams-in-a-text-syntax-replace-activity-models]]"]
tags: [issue]
severity: major
kind: question
raised-by: "[[STK-008-founders-and-maintainers]]"
resolved: 2026-12-02
---

# Are separate use-case and activity-model types redundant in a configurable requirements hierarchy?

**What's unresolved.** Whether Activity Models remain stored pages in `wiki/activity-models/` or whether Activity Diagrams are generated as projections from flow information carried by requirements. The human wants to settle this with Peter Hruschka and Gernot Starke ([[STK-008-founders-and-maintainers|STK-008]]).

**Affects.** `wiki/activity-models/`, `_system/templates/en/template.activity-model.md`, [[ACT-001-capture|ACT-001]], [[ACT-002-inspect|ACT-002]], the req42 mapping in `docs/req42/README.md` and [[req42]], and any future Activity Diagram projection.

**Context / evidence.**
- [[SRC-008-backlog-structuring-requirements|SRC-008]] offers both Cockburn goal levels and the *Use Case → Activity → Subactivity* preset.
- [[SRC-007-team-meeting-2026-10-12|SRC-007]] lists "Use Case → Activity → Subactivity" without defining whether the lower levels are requirements or flow steps.
- [[SRC-009-additional-requirement-types|SRC-009]] treats use cases as one requirement notation among user story, EARS, prose and report brief.
- During capture of [[SRC-012-functional-requirement-level-and-notation|SRC-012]] on 2026-10-27, the human confirmed that use cases are functional requirements written in use-case notation, with levels `kite`, `sea`, `fish`. The human confirmed that the Activity Model versus Activity Diagram choice remains open.
- No use-case requirements exist yet; when written they are functional-requirement pages with `notation: use-case`. Two `ACT-` pages describe the Capture and Inspect loops.

**Options.**
1. **Keep Activity Models as stored content.** They remain linked to use-case requirements as supporting models.
2. **Make Activity Diagrams projections.** Derive diagrams from requirement flow information; decide how existing `ACT-` pages are represented as part of implementation.

**Resolution.** Option 1, decided 2026-12-02 in
[[DR-042-diagrams-in-a-text-syntax-replace-activity-models|DR-042]]: activity
diagrams are stored pages of the type `diagram`, written in PlantUML or
Mermaid. The former activity models [[ACT-001-capture|ACT-001]] to ACT-005
kept their IDs as diagram pages. No diagram shows what a projection already
shows (decision 2 on https://github.com/systems42-org/systems42/issues/102). If a
projection of activity flows from use-case requirements comes later, the
stored diagrams it duplicates go.
