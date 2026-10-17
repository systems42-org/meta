---
id: FR-004
type: functional-requirement
title: Choose the hierarchy vocabulary per project
status: draft
created: 2026-10-13
updated: 2026-10-15
sources: ["[[SRC-007-team-meeting-2026-10-12]]", "[[SRC-008-backlog-structuring-requirements]]", "[[SRC-009-additional-requirement-types]]"]
related: ["[[DR-012-functional-requirement-stereotypes]]", "[[STK-002-requirements-engineers]]", "[[STK-003-product-owners]]", "[[GLO-011-backlog-axis]]", "[[GLO-009-goal-level]]", "[[ISS-019-use-cases-folder-redundant]]", "[[FR-023-requirements-schemas]]", "[[GLO-015-requirements-schema]]", "[[GLO-013-requirement-notation]]"]
tags: [functional-requirement]
stereotype: story
parent: ["[[FR-003-configurable-requirements-hierarchy]]"]
priority: Must
release: backlog
lane: backbone
order:
goal: ["[[GOAL-005-fast-adoption]]"]
---

# Choose the hierarchy vocabulary per project

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-002-requirements-engineers|requirements engineer]] I want **to choose,
per project, how many hierarchy levels there are and what each level is
called**, so that **the backlog uses my team's vocabulary instead of a fixed
one**.

**Acceptance criteria.** > follows [[acceptance-criteria]]
- Given a new project, when I configure nothing, then the hierarchy is
  Epic → Feature → Story (3 levels, req42 section 04).
- Given a new project, when I pick one of the offered vocabularies
  (Epic → Feature → Story; Cockburn [[GLO-009-goal-level|goal levels]] cloud,
  kite, sea, fish, clam; Use Case → Activity → Subactivity;
  Bounded Context → …), then templates, dashboard and reports name the levels
  that way.
- Given a Jira-style team, when I choose two levels (e.g. Epic → Story), then
  the hierarchy has exactly those two levels.
- Given none of the offered vocabularies fits, when I define my own level names
  (2–4 levels), then they are used everywhere the offered ones would be.
- Given a project with captured requirements, when I rename or add a level
  later, then existing requirements keep their place in the hierarchy.
- Given a new project, when I pick a vocabulary, then I pick a whole
  [[GLO-015-requirements-schema|requirements schema]]: agile, use case, EARS,
  prose or data, each bundling its levels with its
  [[GLO-013-requirement-notation|notation]] ([[FR-023-requirements-schemas|FR-023]]).

> [!note] Open points
> Two readings of "Use Case → Activity → Subactivity" exist: each Activity a
> requirement page, or a node of an activity model. Both presets are offered;
> the meaning is settled on [[ISS-019-use-cases-folder-redundant|ISS-019]]
> (human, 2026-10-13).
>
> Extended by [[SRC-009-additional-requirement-types|SRC-009]] (human,
> 2026-10-15): choosing the vocabulary and choosing the notation are one
> setting, the requirements schema. Title and ID are kept; the choice now
> covers the whole schema.

## Hierarchy

- **Parent:** [[FR-003-configurable-requirements-hierarchy|FR-003]].
