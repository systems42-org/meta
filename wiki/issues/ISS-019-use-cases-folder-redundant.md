---
id: ISS-019
type: issue
title: Are separate use-case and activity-model types redundant in a configurable requirements hierarchy?
status: open
created: 2026-10-13
updated: 2026-10-15
sources: ["[[SRC-008-backlog-structuring-requirements]]", "[[SRC-007-team-meeting-2026-10-12]]", "[[SRC-009-additional-requirement-types]]"]
related: ["[[FR-003-configurable-requirements-hierarchy]]", "[[FR-004-choose-the-hierarchy-vocabulary-per-project]]", "[[FR-012-visualise-the-requirements-hierarchy]]", "[[GLO-011-backlog-axis]]", "[[GLO-009-goal-level]]", "[[GLO-008-req42-section]]", "[[ACT-001-capture]]", "[[ACT-002-inspect]]", "[[DR-012-functional-requirement-stereotypes]]", "[[DR-018-projections-from-typed-edges]]", "[[STK-008-founders-and-maintainers]]", "[[FR-023-requirements-schemas]]", "[[FR-024-write-requirements-as-cockburn-style-use-cases]]", "[[GLO-013-requirement-notation]]"]
tags: [issue]
severity: major
kind: question
raised-by: "[[STK-008-founders-and-maintainers]]"
resolved: null
---

# Are separate use-case and activity-model types redundant in a configurable requirements hierarchy?

**What's unresolved.** Three linked questions, which the human wants to settle with Peter Hruschka and Gernot Starke ([[STK-008-founders-and-maintainers|STK-008]]):

1. **Use cases.** The wiki keeps use cases as their own content type in `wiki/use-cases/` (`UC-NNN`), separate from functional requirements (`FR-NNN`). The human's reading (2026-10-13): a use case **is** a functional requirement, belonging to req42 section 04 (Product Backlog); only a use-case *diagram* is a supporting model (section 05). With a configurable hierarchy ([[FR-003-configurable-requirements-hierarchy|FR-003]], [[FR-004-choose-the-hierarchy-vocabulary-per-project|FR-004]]), use cases become one way of structuring the backlog, which makes a separate folder and type look redundant.
2. **What an "Activity" level is.** The team meeting lists the preset *Use Case → Activity → Subactivity* without defining it. Two readings: (a) **Cockburn-style** — every level is a use case at a lower [[GLO-009-goal-level|goal level]] (kite → sea → fish); (b) **flow refinement** — only the top level is a use case, and Activities/Subactivities are the steps of its flow, i.e. nodes of an activity diagram, with no goal, alternates or postconditions of their own. Both are offered as presets in FR-004 (human decision, 2026-10-13); which pages reading (b) produces — thin FR pages, or nodes inside an activity model — is open.
3. **Activity models.** Why is there a `wiki/activity-models/` folder at all? The human expects an activity model to be a **derived view** — a projection of the hierarchy's flow steps, like the story map and the context diagram ([[DR-018-projections-from-typed-edges|DR-018]], [[FR-012-visualise-the-requirements-hierarchy|FR-012]]) — not a stored content type; Hruschka and Starke may disagree.

**Affects.** `wiki/use-cases/`, `_templates/use-case.md`; `wiki/activity-models/`, `_templates/activity-model.md` and the existing pages [[ACT-001-capture|ACT-001]] and [[ACT-002-inspect|ACT-002]]; [[DR-012-functional-requirement-stereotypes|DR-012]] (which kept the use case as its own type); the req42 mapping in `docs/req42/README.md` and the [[req42]] anchor, which list `wiki/use-cases/` and `wiki/activity-models/` under section 05; [[FR-003-configurable-requirements-hierarchy|FR-003]] and [[FR-004-choose-the-hierarchy-vocabulary-per-project|FR-004]]; the `UC-` prefix in block-scoped IDs ([[FR-020-block-scoped-requirement-ids|FR-020]]).

**Context / evidence.**
- [[SRC-008-backlog-structuring-requirements|SRC-008]] makes use cases an alternative backlog axis, with Cockburn goal levels as hierarchy levels.
- [[SRC-007-team-meeting-2026-10-12|SRC-007]] (minutes, German): the configurable terminology lists "Use Case → Activity → Subactivity" with no further detail.
- [[DR-012-functional-requirement-stereotypes|DR-012]]: "The use-case template was enriched (Cockburn style) but remains its **own** type."
- `docs/req42/README.md`: "05 Supporting Models … `wiki/use-cases/`, `wiki/activity-models/`, `wiki/data-models/`". req42 itself describes supporting models as graphical aids linked to backlog items, used when they help.
- [[SRC-009-additional-requirement-types|SRC-009]] (2026-10-15) treats the Cockburn-style use case as one [[GLO-013-requirement-notation|requirement notation]] among user story, EARS, prose and report brief, chosen per project or building block as part of a requirements schema ([[FR-023-requirements-schemas|FR-023]], [[FR-024-write-requirements-as-cockburn-style-use-cases|FR-024]]). That supports the human's reading in question 1. Recorded as evidence; the issue stays open for Hruschka/Starke (human, 2026-10-15).
- No `UC-` pages exist yet. Two `ACT-` pages exist (the Capture and Inspect loops); they would need to become requirement pages or be regenerated as views.

**Options.**
1. **Fold use cases into functional requirements; activity models become views** — one requirement type with the configured vocabulary; the use-case template's sections (main flow, alternates, postconditions) become optional body sections; activity diagrams are projected from flow steps. Single backlog graph; [[DR-012-functional-requirement-stereotypes|DR-012]] superseded; ACT-001/002 migrated.
2. **Fold use cases in, keep activity models stored** — activity models stay a section 05 type, linked to requirements; "Activity" levels in the preset are nodes inside them.
3. **Keep both types, move use cases to section 04** — `UC-` pages stay, the req42 mapping is corrected; two types share one backlog hierarchy.
4. **Keep everything as is** — use cases and activity models stay section 05 supporting models; contradicts the human's reading and FR-004.

**Resolution.** <open>
