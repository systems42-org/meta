---
id: FR-020
type: functional-requirement
title: Block-scoped requirement IDs
status: deprecated
created: 2026-10-13
updated: 2026-12-02
sources: ["[[SRC-008-backlog-structuring-requirements]]"]
related: ["[[ISS-017-id-allocation-across-parallel-branches]]", "[[DT-006-building-block]]", "[[STK-001-business-analysts]]", "[[DT-004-inspect]]", "[[FR-003-configurable-requirements-hierarchy]]", "[[FR-016-spec-inspection]]"]
tags: [functional-requirement]
stereotype: agile
level: feature
parent: []
priority: Should
release: backlog
lane: platform
order: 1
goal: ["[[GOAL-003-current-spec-at-near-zero-maintenance]]", "[[GOAL-007-faster-product-delivery-with-ai]]"]
---

# Block-scoped requirement IDs

> [!note] Deprecated 2026-12-02
> The human decided against IDs per building block. IDs stay `TYPE-NNN`, and
> `metamodel-lint` catches collisions, see
> [[ISS-017-id-allocation-across-parallel-branches|ISS-017]].

## Story

As a [[STK-001-business-analysts|business analyst]] working on my own building block in a separate branch I want **requirement IDs that are numbered per building block**, so that **parallel branches on different building blocks never produce the same ID**.

**PROBLEM / GOAL**

Global numbering caused ID collisions when several Git branches independently incremented the same counter, effectively breaking branching ([[ISS-017-id-allocation-across-parallel-branches|ISS-017]]). An analyst typically works within one building block, so scoping counters per block avoids collisions while keeping parallel work possible.

**Behaviour (human-confirmed 2026-10-13).**
- Applies to **functional requirements and use cases** only. All other types keep project-wide `TYPE-NNN`.
- Format **`TYPE-BLOCK-NNN`**, type first, e.g. `FR-DASH-001`, `FR-CAP-003`. `BLOCK` is the [[DT-006-building-block|building block]]'s short code; each block keeps its own counter. Type first keeps the existing prefix rule intact and sorts files by block within each type folder.
- The block code is part of the ID because link targets resolve by filename and must be unique across the vault; bare per-block numbers would be ambiguous in prose, commits and the dashboard.
- When an item moves to another building block it gets a new ID ([[FR-021-move-a-requirement-to-another-building-block|FR-021]]).
- **Block code**: declared on the building block itself, 2–5 uppercase letters, unique per project, never reused.
- **Safety net**: two branches on the *same* building block can still collide; a duplicate-ID check catches this (cf. [[ISS-017-id-allocation-across-parallel-branches|ISS-017]] option 2) and is part of [[DT-004-inspect|Inspect]] ([[FR-016-spec-inspection|FR-016]]).

**Acceptance criteria.** (> follows [[acceptance-criteria]])

- **Given** two pages carry the same ID **when** Inspect runs **then** it reports the collision as a finding naming both files.

**Success metric(s).**

Zero ID collisions between branches that work on different building blocks.

**Scope.** in: FR and UC IDs; detection of same-block collisions. out: IDs of all other types; *preventing* same-block collisions.

## Hierarchy

- **Parent:** none. Related: [[FR-003-configurable-requirements-hierarchy|FR-003]] (the hierarchy whose items it numbers).
- **Children:** [[FR-021-move-a-requirement-to-another-building-block|FR-021]].

> [!note] Open points
> This is one of several options for [[ISS-017-id-allocation-across-parallel-branches|ISS-017]], which stays open; the human and Peter Hruschka question whether IDs are needed at all. Where the block code is declared in detail waits for an arc42 content type ([[CON-004-architecture-documented-with-arc42|CON-004]]).
