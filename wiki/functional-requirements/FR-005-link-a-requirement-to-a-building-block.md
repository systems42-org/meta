---
id: FR-005
type: functional-requirement
title: Link a requirement to a building block
status: draft
created: 2026-10-13
updated: 2026-10-13
sources: ["[[SRC-007-team-meeting-2026-10-12]]"]
related: ["[[STK-002-requirements-engineers]]", "[[STK-004-software-system-architects]]", "[[FR-007-record-the-level-1-building-block-view]]"]
tags: [functional-requirement]
stereotype: story
parent: ["[[FR-003-configurable-requirements-hierarchy]]", "[[FR-006-architecture-documentation-arc42]]"]
priority: Must
release: backlog
lane: backbone
order:
goal: ["[[GOAL-004-spec-and-code-in-sync]]", "[[GOAL-006-predictable-change-effort]]"]
---

# Link a requirement to a building block

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-004-software-system-architects|software architect]] I want **to link a
requirement, at any level of the hierarchy, to the architecture building
block(s) that realise it**, so that **I can see which parts of the system a
requirement touches, and which requirements a building block serves**.

**Acceptance criteria.** > follows [[acceptance-criteria]]
- Given a building block "Dashboard" in the building block view, when I link a
  feature to it, then the feature page shows the link and the building block
  lists the feature.
- Given a requirement at any hierarchy level (e.g. an epic, a use case, an
  activity), when I link it, then the link works the same way at every level.
- Given a requirement linked to several building blocks, then all of them are
  shown.

## Hierarchy

- **Parents:** [[FR-003-configurable-requirements-hierarchy|FR-003]] and
  [[FR-006-architecture-documentation-arc42|FR-006]] — one story serving both
  features (the backlog is a graph, [[0012-functional-requirement-stereotypes|ADR-0012]]).

> [!note] Open points
> - The meeting listed this twice (hierarchy: "each level can be linked to
>   architecture building blocks"; architecture integration: "link architecture
>   elements to requirements"); merged here on the human's confirmation
>   (2026-10-13). Priority Must.
> - Needs building blocks to exist first:
>   [[FR-007-record-the-level-1-building-block-view|FR-007]].
