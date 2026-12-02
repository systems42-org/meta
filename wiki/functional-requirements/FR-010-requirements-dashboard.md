---
id: FR-010
type: functional-requirement
title: Requirements dashboard
status: draft
created: 2026-10-13
updated: 2026-11-19
sources: ["[[SRC-007-team-meeting-2026-10-12]]", "[[SRC-014-dashboard-building-block]]", "[[SRC-036-dashboard-requirements-one-home]]"]
related: ["[[DT-002-starter-kit]]", "[[STK-001-business-analysts]]", "[[STK-007-subject-matter-experts]]", "[[STK-009-workshop-facilitator]]", "[[FR-029-implement-requirements]]"]
tags: [functional-requirement]
stereotype: agile
level: feature
building-blocks: ["[[BB-001-dashboard]]"]
parent: []
priority: Must
release: backlog
lane: display
order:
goal: ["[[GOAL-005-fast-adoption]]", "[[GOAL-002-reliable-specifications-faster]]"]
---

# Requirements dashboard

## Story

As a [[STK-007-subject-matter-experts|subject matter expert]] without Obsidian I
want **a readable, browsable view of the spec**, so that **I can review and
discuss requirements without knowing the vault's file structure**.

**PROBLEM / GOAL**

The dashboard is part of the shipped [[DT-002-starter-kit|Starter Kit]] and
exists. Its requirements, quality requirements and decisions live in the
[systems42-dashboard](https://github.com/systems42-org/systems42-dashboard) repository, which holds the
dashboard's code too ([the functional requirements](https://github.com/systems42-org/systems42-dashboard/tree/main/wiki/functional-requirements)).
This feature is the product-level statement in the Systems42 wiki: the
reason the dashboard is part of the method, and the driver of
[[BB-001-dashboard]].

**Success metric(s).** A reviewer finds a given requirement and its context
without opening a markdown file.

**Scope.** in: what the dashboard shows, how it shows hierarchies, how it
filters noise. · out: editing requirements in the dashboard.

## Hierarchy

- **Parent:** none.
- **Children:** none in this wiki. The dashboard's own requirements are in
  [systems42-dashboard](https://github.com/systems42-org/systems42-dashboard/tree/main/wiki/functional-requirements).

> [!note] Open points
> - Created during capture as the grouping parent for the meeting's
>   "Dashboard" table. Priority Must — the dashboard is part of the Starter Kit
>   by definition ([[DT-002-starter-kit|GLO-002]]); confirmed by the human
>   (2026-10-13).

## History

> Created at the team meeting of 2026-10-12 as the grouping parent for the dashboard's requirements. Until 2026-11-19 it had four stories (FR-011, FR-012, FR-013, FR-034; FR-034 also had FR-029 as a parent) and was driven by QR-004 and by the dashboard decision records DR-022, DR-023, DR-025, DR-032 and DR-033. DR-024 is not one of them and stays. The requirements and the quality requirement now live in systems42-dashboard, and the decision records became requirements there and one small decision record ([[SRC-036-dashboard-requirements-one-home]], [meta issue #49](https://github.com/systems42-org/meta/issues/49)). This feature stays as the product-level statement.
