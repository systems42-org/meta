---
id: FR-019
type: functional-requirement
title: Inherit the stereotype from the parent requirement
status: draft
created: 2026-10-13
updated: 2026-12-08
sources: ["[[SRC-008-backlog-structuring-requirements]]", "[[SRC-009-additional-requirement-types]]", "[[SRC-012-functional-requirement-level-and-notation]]"]
related: ["[[DT-011-backlog-axis]]", "[[DT-013-requirement-stereotype]]", "[[FR-004-choose-the-hierarchy-vocabulary-per-project]]", "[[FR-022-hierarchical-sub-indexes]]", "[[FR-023-requirements-schemas]]", "[[DT-015-requirements-schema]]", "[[FR-027-specify-an-information-need-as-report-brief-and-metric-definitions]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-003-configurable-requirements-hierarchy]]"]
priority: Could
lane: backbone
order:
goal: ["[[GOAL-005-fast-adoption]]"]
delivery: implemented
delivery-checked: 2026-12-08T20:38:57+01:00
---

# Inherit the stereotype from the parent requirement

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-002-requirements-engineers|requirements engineer]] I want **a new requirement to take its parent's requirement stereotype and the next lower level by default**, so that **one part of the system, such as "Reporting", stays in one stereotype and I choose that stereotype only once, on its top requirement**.

**Acceptance criteria.** > follows [[acceptance-criteria]]
- Given a kite-level use case, when I capture a child of it without choosing a requirement stereotype or level, then the child is a use case at level sea. A child of a sea-level use case is a use case at level fish.
- Given a kite-level use case, when I capture a child at level fish, then Capture accepts it. A sea-level use case can be inserted later and the fish moved under it.
- Given a use case, then none of its use-case children has the same level or a higher one, so a kite never has a kite as a child.
- Given a project whose default is Agile and a top requirement "Reporting" with the requirement stereotype EARS, when I capture a child of it without choosing a stereotype, then the child has the stereotype EARS. A requirement without a parent gets the project default.
- Given I choose a stereotype for a child that differs from its parent's, then Capture keeps my choice.
- Given a requirement with several parents with different stereotypes, when no stereotype is chosen, then Capture asks which stereotype applies.

## Hierarchy

- **Parent:** [[FR-003-configurable-requirements-hierarchy|FR-003]].
