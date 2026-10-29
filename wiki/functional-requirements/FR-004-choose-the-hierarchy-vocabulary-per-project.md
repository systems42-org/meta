---
id: FR-004
type: functional-requirement
title: Choose the hierarchy vocabulary per project
status: draft
created: 2026-10-13
updated: 2026-10-27
sources: ["[[SRC-007-team-meeting-2026-10-12]]", "[[SRC-008-backlog-structuring-requirements]]", "[[SRC-009-additional-requirement-types]]", "[[SRC-012-functional-requirement-level-and-notation]]"]
related: ["[[DR-012-functional-requirement-stereotypes]]", "[[STK-002-requirements-engineers]]", "[[STK-003-product-owners]]", "[[GLO-011-backlog-axis]]", "[[GLO-009-goal-level]]", "[[ISS-019-use-cases-folder-redundant]]", "[[FR-023-requirements-schemas]]", "[[GLO-015-requirements-schema]]", "[[GLO-013-requirement-notation]]"]
tags: [functional-requirement]
notation: agile
level: story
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
- Given a new project, when I choose a notation, then its ordered levels and
  writing form govern new functional requirements; the default is Agile with
  Epic → Feature → Story.
- Given a team that wants a shorter hierarchy, when I define a custom notation
  with two levels (e.g. Epic → Story), then the hierarchy has exactly those two
  levels.
- Given none of the shipped notations fits, when I define a custom notation
  with 2–4 levels, then capture uses its levels and writing form.
- Given a project with captured requirements, when I rename or add a level
  later, then existing requirements keep their place in the hierarchy.
- Given a project with a default notation, when I explicitly choose a different
  notation while capturing one requirement, then that requirement uses the
  explicit notation; otherwise it uses the applicable Building Block notation
  or project default, in that order ([[FR-023-requirements-schemas|FR-023]]).

> [!note] Open points
> The former preset "Use Case → Activity → Subactivity" is not the use-case
> notation. Use-case notation uses Cockburn levels `kite`, `sea`, and `fish`;
> whether Activity Models remain stored or Activity Diagrams become projections
> remains open on [[ISS-019-use-cases-folder-redundant|ISS-019]].

## Hierarchy

- **Parent:** [[FR-003-configurable-requirements-hierarchy|FR-003]].
