---
id: FR-006
type: functional-requirement
title: Architecture documentation (arc42)
status: draft
created: 2026-10-13
updated: 2026-11-19
sources: ["[[SRC-007-team-meeting-2026-10-12]]"]
related: ["[[STK-004-software-system-architects]]", "[[STK-005-development-teams]]", "[[FR-009-decision-records]]", "[[CON-004-architecture-documented-with-arc42]]"]
tags: [functional-requirement]
stereotype: agile
level: feature
parent: []
priority: Must
release: backlog
lane: backbone
order:
goal: ["[[GOAL-004-spec-and-code-in-sync]]", "[[GOAL-007-faster-product-delivery-with-ai]]"]
---

# Architecture documentation (arc42)

## Story

As a [[STK-004-software-system-architects|software architect]] I want **to
document the architecture in the same vault as the requirements, following
arc42, with its own content types and schema**, so that **requirements and
architecture are kept together, linked, and usable by the AI**.

**PROBLEM / GOAL**

Systems42 covers requirements (req42) and architecture (arc42), but only the
requirements side has content types. The dashboard's Architecture area ships
"visible and empty" (DR-033 (retired, now [systems42-dashboard FR-017](https://github.com/systems42-org/systems42-dashboard/blob/main/wiki/functional-requirements/FR-017-browse-by-area-and-section.md))),
so architecture knowledge — even coarse decisions such as "the dashboard is a
building block" — has nowhere to live and nothing to link to.

**Success metric(s).** Every arc42 section the dashboard shows in the
Architecture area has a content type, a template and at least one captured page
in this vault.

**Scope.** in: arc42 content types, templates and schema; the building block
view; links from requirements to building blocks; architecture as input for
code generation and planning. · out: architecture decisions as a separate
arc42-only type — decisions are shared, see [[FR-009-decision-records|FR-009]].

## Hierarchy

- **Parent:** none.
- **Children:** [[FR-007-record-the-level-1-building-block-view|FR-007]],
  [[FR-005-link-a-requirement-to-a-building-block|FR-005]],
  [[FR-008-use-architecture-information-in-code-generation-and-planning|FR-008]].

> [!note] Open points
> - Always planned, not yet done (human, 2026-10-13); priority Must. Using the
>   full arc42 template is itself settled: [[CON-004-architecture-documented-with-arc42|CON-004]].
> - As soon as the arc42 sections exist, add **Dashboard** as the first
>   building block of this vault (the meeting's example).
> - Adding content types is a schema change (`AGENTS.md`, `_templates/`),
>   delivered by PR.
