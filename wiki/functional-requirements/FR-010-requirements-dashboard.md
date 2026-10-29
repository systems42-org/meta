---
id: FR-010
type: functional-requirement
title: Requirements dashboard
status: draft
created: 2026-10-13
updated: 2026-10-28
sources: ["[[SRC-007-team-meeting-2026-10-12]]", "[[SRC-014-dashboard-building-block]]"]
related: ["[[GLO-002-starter-kit]]", "[[DR-033-dashboard-three-areas-two-levels-hide-list]]", "[[STK-001-business-analysts]]", "[[STK-007-subject-matter-experts]]", "[[STK-009-workshop-facilitator]]", "[[QR-004-current-browser-support]]", "[[FR-029-implement-requirements]]"]
tags: [functional-requirement]
notation: agile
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

The dashboard is part of the shipped [[GLO-002-starter-kit|Starter Kit]] and
exists ([[DR-022-dashboard-self-shutdown-lifecycle|DR-022]] to [[DR-033-dashboard-three-areas-two-levels-hide-list|DR-033]]). This feature groups the dashboard requirements
from the meeting of 2026-10-12 so they have a parent.

**Success metric(s).** A reviewer finds a given requirement and its context
without opening a markdown file.

**Scope.** in: what the dashboard shows, how it shows hierarchies, how it
filters noise. · out: editing requirements in the dashboard.

## Hierarchy

- **Parent:** none.
- **Children:** [[FR-011-configure-what-the-dashboard-shows|FR-011]] (legacy “implemented” marker; verify through Implement),
  [[FR-012-visualise-the-requirements-hierarchy|FR-012]],
  [[FR-013-hide-cross-references-and-metadata|FR-013]],
  [[FR-034-show-delivery-status-on-the-dashboard|FR-034]].

> [!note] Open points
> - Created during capture as the grouping parent for the meeting's
>   "Dashboard" table. Priority Must — the dashboard is part of the Starter Kit
>   by definition ([[GLO-002-starter-kit|GLO-002]]); confirmed by the human
>   (2026-10-13).
