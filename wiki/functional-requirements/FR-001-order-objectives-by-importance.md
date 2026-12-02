---
id: FR-001
type: functional-requirement
title: Order objectives by importance
status: draft
created: 2026-10-07
updated: 2026-10-24
sources: ["[[SRC-004-additional-requirements]]"]
related: ["[[GOAL-007-faster-product-delivery-with-ai]]", "[[STK-002-requirements-engineers]]", "[[STK-006-it-management]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: []
priority: Should
release: backlog
lane: backbone
order:
goal: ["[[GOAL-002-reliable-specifications-faster]]"]
---

# Order objectives by importance

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-002-requirements-engineers|requirements engineer]] I want **to give
each objective an explicit order of importance under its vision**, so that
**the most prominent objective leads in the goal tree, dashboard and reports,
independent of its stable ID**.

**Acceptance criteria.** > follows [[acceptance-criteria]]
- Given a vision with several objectives, when each objective carries an
  order value, then every projection of the goal tree (dashboard, index,
  vision's objective list) shows them in that order.
- Given an objective without an order value, then it is listed after all
  ordered objectives (by ID).
- Given objectives are reordered, then no ID changes.

## Hierarchy

No parent yet — no epic/feature for goal management exists in the backlog.

> [!note] Open points
> - Raised while capturing [[SRC-004-additional-requirements|SRC-004]]: the human
>   wanted [[GOAL-007-faster-product-delivery-with-ai|GOAL-007]] as "goal no. 1"
>   without renumbering IDs (2026-10-07). Requirement on Systems42 itself — this
>   vault builds Systems42.
> - Implementing it adds a field to the goal template → a `CHANGELOG.md` entry;
>   a decision record only if it changes the goal type's meaning or a projection
>   (the **Decisions** convention in `AGENTS.md`).
> - `priority: Should` confirmed by the human (2026-10-07).
