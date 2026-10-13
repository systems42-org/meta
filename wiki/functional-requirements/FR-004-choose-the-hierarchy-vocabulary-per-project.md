---
id: FR-004
type: functional-requirement
title: Choose the hierarchy vocabulary per project
status: draft
created: 2026-10-13
updated: 2026-10-13
sources: ["[[SRC-007-team-meeting-2026-10-12]]"]
related: ["[[0012-functional-requirement-stereotypes]]", "[[STK-002-requirements-engineers]]", "[[STK-003-product-owners]]"]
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
- Given a new project, when I pick one of the offered vocabularies
  (Epic → Feature → Story, Use Case → Activity → Subactivity,
  Bounded Context → …), then templates, dashboard and reports name the levels
  that way.
- Given none of the offered vocabularies fits, when I define my own level names
  (3–4 levels), then they are used everywhere the offered ones would be.
- Given a project with captured requirements, when I rename or add a level
  later, then existing requirements keep their place in the hierarchy.

## Hierarchy

- **Parent:** [[FR-003-configurable-requirements-hierarchy|FR-003]].
