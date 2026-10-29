---
id: FR-012
type: functional-requirement
title: Visualise the requirements hierarchy
status: draft
created: 2026-10-13
updated: 2026-10-28
sources: ["[[SRC-007-team-meeting-2026-10-12]]", "[[SRC-014-dashboard-building-block]]"]
related: ["[[FR-003-configurable-requirements-hierarchy]]", "[[DR-018-projections-from-typed-edges]]", "[[STK-001-business-analysts]]"]
tags: [functional-requirement]
notation: agile
level: story
building-blocks: ["[[BB-001-dashboard]]"]
parent: ["[[FR-010-requirements-dashboard]]"]
priority: Should
release: backlog
lane: display
order:
goal: ["[[GOAL-002-reliable-specifications-faster]]"]
---

# Visualise the requirements hierarchy

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-001-business-analysts|business analyst]] I want **to see the
requirements hierarchy as a diagram, and a detail diagram for an element I
select**, so that **I grasp the structure at a glance instead of reading
lists**.

**Acceptance criteria.** > follows [[acceptance-criteria]]
- Given a captured hierarchy, when I open it in the dashboard, then it is drawn
  as a diagram (e.g. a use-case diagram for use-case vocabularies), using the
  project's level names ([[FR-004-choose-the-hierarchy-vocabulary-per-project|FR-004]]).
- Given I select one element, then a detail diagram shows its children and its
  linked building blocks.
- Given a page changes, then the diagram reflects it without manual redrawing
  (a projection, [[DR-018-projections-from-typed-edges|DR-018]]).

## Hierarchy

- **Parent:** [[FR-010-requirements-dashboard|FR-010]].
