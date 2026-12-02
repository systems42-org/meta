---
id: FR-007
type: functional-requirement
title: Record the level-1 building block view
status: draft
created: 2026-10-13
updated: 2026-10-27
sources: ["[[SRC-007-team-meeting-2026-10-12]]", "[[SRC-013-implement-loop-definition]]"]
related: ["[[STK-004-software-system-architects]]", "[[FR-005-link-a-requirement-to-a-building-block]]", "[[CON-004-architecture-documented-with-arc42]]", "[[DT-006-building-block]]", "[[FR-029-implement-requirements]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-006-architecture-documentation-arc42]]"]
priority: Must
release: backlog
lane: backbone
order:
goal: ["[[GOAL-004-spec-and-code-in-sync]]"]
delivery: implemented
delivery-checked: 2026-10-27T21:44:55+01:00
---

# Record the level-1 building block view

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-004-software-system-architects|software architect]] I want **to record
the top-level building blocks of the system and the coarse decisions behind
them**, so that **requirements can be linked to them and everyone sees the
system's main parts**.

**Acceptance criteria.** > follows [[acceptance-criteria]]
- Given a vault with arc42 content types, when I capture a building block
  (e.g. "Dashboard"), then it appears in the Building Block View section of the
  dashboard's Architecture area.
- Given a level-1 building block, then it can carry a short responsibility
  statement and links to the requirements it serves.

## Hierarchy

- **Parent:** [[FR-006-architecture-documentation-arc42|FR-006]].

> [!note] Open points
> - Rated "Hoch" in the meeting (→ Should by the agreed mapping); raised to
>   **Must** because the Must story
>   [[FR-005-link-a-requirement-to-a-building-block|FR-005]] has nothing to link
>   to without it (2026-10-13).
> - Delivery backfilled after reviewing the merged building-block implementation (PR #23): A2 lists the Building Block View, and the building-block template and detail page provide responsibility and linked drivers.
