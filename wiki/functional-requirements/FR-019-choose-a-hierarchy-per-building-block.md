---
id: FR-019
type: functional-requirement
title: Inherit the notation from the parent requirement
status: draft
created: 2026-10-13
updated: 2026-12-08
sources: ["[[SRC-008-backlog-structuring-requirements]]", "[[SRC-009-additional-requirement-types]]", "[[SRC-012-functional-requirement-level-and-notation]]"]
related: ["[[DT-011-backlog-axis]]", "[[DT-013-requirement-notation]]", "[[FR-004-choose-the-hierarchy-vocabulary-per-project]]", "[[FR-022-hierarchical-sub-indexes]]", "[[FR-023-requirements-schemas]]", "[[DT-015-requirements-schema]]", "[[FR-027-specify-an-information-need-as-report-brief-and-metric-definitions]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-003-configurable-requirements-hierarchy]]"]
priority: Could
lane: backbone
order:
goal: ["[[GOAL-005-fast-adoption]]"]
---

# Inherit the notation from the parent requirement

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-002-requirements-engineers|requirements engineer]] I want **a new requirement to take its parent's notation and the next lower level by default**, so that **one part of the system, such as "Reporting", stays in one notation and I choose that notation only once, on its top requirement**.

**Acceptance criteria.** > follows [[acceptance-criteria]]
- Given a kite-level use case, when I capture a child of it without choosing a notation, then the child is a use case at level sea. A child of a sea-level use case is a use case at level fish.
- Given a use case, then none of its use-case children has the same level or a higher one, so a kite never has a kite as a child.
- Given a project whose default is Agile and a top requirement "Reporting" written in EARS, when I capture a child of it without choosing a notation, then the child is written in EARS. A requirement without a parent gets the project default.
- Given I choose a notation for a child that differs from its parent's, then Capture keeps my choice.
- Given a requirement with several parents in different notations, when no notation is chosen, then Capture asks which notation applies.
- Given a parent with its own notation, then the [[FR-022-hierarchical-sub-indexes|sub-index]] below it uses the levels of that notation.

## Hierarchy

- **Parent:** [[FR-003-configurable-requirements-hierarchy|FR-003]].

> [!note] Open points
> - Origin: [[SRC-008-backlog-structuring-requirements|SRC-008]] ("different teams or contexts may want different structuring strategies"). The human's example (2026-10-13): "reporting" in a business application cannot be described well with user stories or use cases. Priority Could, for later.
> - The human decided on 2026-12-08 that the parent requirement, not the building block, supplies the default notation. The notation describes the kind of requirement, and the `building-blocks:` assignment is often unknown when a requirement is captured. A mix of notations below one parent is a deliberate exception, such as an Agile story that refines a sea- or fish-level use case ([[DR-038-functional-requirement-notations-and-levels|DR-038]]).
> - Reporting uses its chosen notation ([[FR-023-requirements-schemas|FR-023]], [[FR-027-specify-an-information-need-as-report-brief-and-metric-definitions|FR-027]]). The parent-to-child rule extends the default order on [[DT-013-requirement-notation|requirement notation]] (explicit choice, then parent, then project, then the type's default), so the metamodel's `stereotype` field needs one more step.
