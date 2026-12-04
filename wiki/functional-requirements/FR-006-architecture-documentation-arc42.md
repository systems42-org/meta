---
id: FR-006
type: functional-requirement
title: Document the architecture with arc42
aliases: ["Architecture documentation (arc42)"]
status: draft
created: 2026-10-13
updated: 2026-12-04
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

# Document the architecture with arc42

## Story

As a [[STK-004-software-system-architects|software architect]] I want **to
document the architecture in the same vault as the requirements, following
arc42, with its own content types and schema**, so that **requirements and
architecture are kept together, linked, and usable by the AI**.

**PROBLEM / GOAL**

Systems42 covers requirements (req42) and architecture (arc42). Architecture
knowledge, even a coarse decision such as "the dashboard is a building block",
needs a place to live and pages that requirements can link to.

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
