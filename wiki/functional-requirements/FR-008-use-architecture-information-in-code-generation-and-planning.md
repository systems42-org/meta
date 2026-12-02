---
id: FR-008
type: functional-requirement
title: Use architecture information in code generation and planning
status: draft
created: 2026-10-13
updated: 2026-10-13
sources: ["[[SRC-007-team-meeting-2026-10-12]]"]
related: ["[[STK-005-development-teams]]", "[[STK-004-software-system-architects]]", "[[GOAL-004-spec-and-code-in-sync]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-006-architecture-documentation-arc42]]"]
priority: Could
release: backlog
lane: backbone
order:
goal: ["[[GOAL-004-spec-and-code-in-sync]]", "[[GOAL-007-faster-product-delivery-with-ai]]"]
---

# Use architecture information in code generation and planning

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-005-development-teams|developer]] I want **the AI to read the
documented architecture when it generates code, and to keep it current when it
plans changes**, so that **generated code fits the intended structure and the
architecture documentation does not go stale**.

**Acceptance criteria.** > follows [[acceptance-criteria]]
- Given a documented building block view, when the AI generates code for a
  requirement linked to a building block, then the code is placed in and named
  after that building block.
- Given a planned change that adds or splits a building block, when it is
  planned with the AI (a future "planning" skill), then the building block view
  is updated as part of the plan.

## Hierarchy

- **Parent:** [[FR-006-architecture-documentation-arc42|FR-006]].

> [!note] Open points
> - "Planning" skill named by the human (2026-10-13); it does not exist yet.
