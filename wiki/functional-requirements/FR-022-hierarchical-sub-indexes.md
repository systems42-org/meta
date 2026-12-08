---
id: FR-022
type: functional-requirement
title: Hierarchical sub-indexes
status: draft
created: 2026-10-13
updated: 2026-12-08
sources: ["[[SRC-008-backlog-structuring-requirements]]"]
related: ["[[DT-012-sub-index]]", "[[DT-007-building-block-level]]", "[[QR-003-sub-index-navigability]]", "[[DR-018-projections-from-typed-edges]]", "[[ISS-017-id-allocation-across-parallel-branches]]", "[[FR-003-configurable-requirements-hierarchy]]", "[[FR-019-inherit-the-stereotype-from-the-parent-requirement]]"]
tags: [functional-requirement]
stereotype: agile
level: feature
parent: []
priority: Should
lane: platform
order: 3
goal: ["[[GOAL-003-current-spec-at-near-zero-maintenance]]", "[[GOAL-002-reliable-specifications-faster]]"]
---

# Hierarchical sub-indexes

## Story

As a [[STK-002-requirements-engineers|requirements engineer]] — and as the LLM working on the spec — I want **one index per building block, nested along the building-block levels**, so that **the relevant part of the spec can be found directly instead of searching one ever-growing global index**.

**PROBLEM / GOAL**

A single global index across all issues, building blocks and pages is expected to become too large and unwieldy. The source's examples: one index for functional requirements overall, one for Dashboard-specific requirements, one for the tiles within the Dashboard.

**Behaviour (human-confirmed 2026-10-13).**
- A **root index** lists the project-wide types (goals, stakeholders, glossary, …) and links down into the tree.
- One [[DT-012-sub-index|sub-index]] per [[DT-006-building-block|building block]], nested like the [[DT-007-building-block-level|building-block levels]], listing the FRs and use cases scoped to it.
- **Issues** stay in the root index (project-wide `ISS-NNN`); each sub-index additionally lists, generated, the open issues that link to its requirements.
- The tree is **logical**: only the index files are nested; content type folders in `wiki/` stay flat (no folder per building block).
- Below a requirement with its own stereotype, the sub-index uses that stereotype's levels ([[FR-019-inherit-the-stereotype-from-the-parent-requirement|FR-019]]; moved here from FR-019 by the human on 2026-12-08).
- Sub-indexes are **generated deterministically from frontmatter** (a projection, cf. [[DR-018-projections-from-typed-edges|DR-018]]), not hand-maintained by the LLM; the LLM's job is to keep frontmatter correct.

**Success metric(s).**

[[QR-003-sub-index-navigability|QR-003]].

**Scope.** in: index tree for requirements. out: per-building-block folders.

## Hierarchy

- **Parent:** none. Related: [[FR-003-configurable-requirements-hierarchy|FR-003]] (the hierarchy it mirrors), [systems42-dashboard FR-047](https://github.com/systems42-org/systems42-dashboard/blob/main/wiki/functional-requirements/FR-047-see-the-requirements-as-a-story-map.md) (the same tree as a diagram).

> [!note] Open points
> Generated indexes also remove the merge conflicts the hand-kept `_system/index.md` produces today (evidence in [[ISS-017-id-allocation-across-parallel-branches|ISS-017]]). Replacing `_system/index.md` changes `AGENTS.md` and the capture workflow — schema follow-up.
