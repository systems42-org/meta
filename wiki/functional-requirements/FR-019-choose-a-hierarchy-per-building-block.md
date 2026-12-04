---
id: FR-019
type: functional-requirement
title: Choose a hierarchy per building block
status: draft
created: 2026-10-13
updated: 2026-12-04
sources: ["[[SRC-008-backlog-structuring-requirements]]", "[[SRC-009-additional-requirement-types]]", "[[SRC-012-functional-requirement-level-and-notation]]"]
related: ["[[DT-011-backlog-axis]]", "[[DT-006-building-block]]", "[[FR-004-choose-the-hierarchy-vocabulary-per-project]]", "[[FR-022-hierarchical-sub-indexes]]", "[[FR-023-requirements-schemas]]", "[[DT-015-requirements-schema]]", "[[FR-027-specify-an-information-need-as-report-brief-and-metric-definitions]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-003-configurable-requirements-hierarchy]]"]
priority: Could
release: backlog
lane: backbone
order:
goal: ["[[GOAL-005-fast-adoption]]"]
---

# Choose a hierarchy per building block

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-002-requirements-engineers|requirements engineer]] I want **to choose a different requirement notation for one building block than the project default**, so that **parts of a system can use the writing form and levels that fit their requirements**.

**Acceptance criteria.** > follows [[acceptance-criteria]]
- Given a project whose default is Agile, when I choose EARS for the building block "Reporting", then requirements assigned to Reporting use EARS and other blocks retain the project default.
- Given a building block with its own notation, then its [[FR-022-hierarchical-sub-indexes|sub-index]] uses the levels defined by that notation.
- Given an FR assigned to several building blocks with different notations, when no notation is explicitly chosen, then Capture asks which notation applies.
- Given an explicit notation on one FR, then it overrides the Building Block and project defaults for that FR.

## Hierarchy

- **Parent:** [[FR-003-configurable-requirements-hierarchy|FR-003]].

> [!note] Open points
> - A mixed backlog complicates the story map and the sub-indexes.
