---
id: FR-019
type: functional-requirement
title: Choose a hierarchy per building block
status: draft
created: 2026-10-13
updated: 2026-10-15
sources: ["[[SRC-008-backlog-structuring-requirements]]", "[[SRC-009-additional-requirement-types]]"]
related: ["[[GLO-011-backlog-axis]]", "[[GLO-006-building-block]]", "[[FR-004-choose-the-hierarchy-vocabulary-per-project]]", "[[FR-022-hierarchical-sub-indexes]]", "[[FR-023-requirements-schemas]]", "[[GLO-015-requirements-schema]]", "[[FR-027-specify-an-information-need-as-report-brief-and-metric-definitions]]"]
tags: [functional-requirement]
stereotype: story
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

As a [[STK-002-requirements-engineers|requirements engineer]] I want **to choose a different hierarchy vocabulary for one building block than the project default**, so that **parts of a system whose requirements fit neither stories nor use cases can be structured in a way that fits them**.

**Acceptance criteria.** > follows [[acceptance-criteria]]
- Given a project whose default is Epic → Feature → Story, when I choose another vocabulary for the building block "Reporting", then requirements scoped to "Reporting" use that vocabulary and all other building blocks keep the default.
- Given a building block with its own vocabulary, then its [[FR-022-hierarchical-sub-indexes|sub-index]] names the levels in that vocabulary.
- Given a project on the agile schema, when I choose the data schema for the building block "Reporting", then its requirements are captured as report briefs and metric definitions ([[FR-027-specify-an-information-need-as-report-brief-and-metric-definitions|FR-027]]) and the rest of the project stays on the agile schema.

## Hierarchy

- **Parent:** [[FR-003-configurable-requirements-hierarchy|FR-003]].

> [!note] Open points
> - Origin: [[SRC-008-backlog-structuring-requirements|SRC-008]] ("different teams or contexts may want different structuring strategies"). The human's example (2026-10-13): "reporting" in a business application cannot be described well with user stories or use cases. Priority Could, for later.
> - A mixed backlog complicates the story map and the sub-indexes. ~~What a structuring approach for cases like reporting would look like is not yet described.~~ Described by [[SRC-009-additional-requirement-types|SRC-009]] (2026-10-15): what a building block chooses is a whole [[GLO-015-requirements-schema|requirements schema]], vocabulary and notation, which is "the style can differ based on building blocks" (human). Reporting gets the data schema ([[FR-023-requirements-schemas|FR-023]], [[FR-027-specify-an-information-need-as-report-brief-and-metric-definitions|FR-027]]).
