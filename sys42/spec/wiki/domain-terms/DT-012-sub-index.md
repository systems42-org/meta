---
id: DT-012
type: domain-term
title: Sub-index
status: draft
created: 2026-10-13
updated: 2026-12-11
sources:
- '[[SRC-008-backlog-structuring-requirements]]'
related:
- '[[DT-006-building-block]]'
- '[[DT-007-building-block-level]]'
- '[[FR-022-hierarchical-sub-indexes]]'
- '[[QR-003-sub-index-navigability]]'
tags:
- domain-term
aliases:
- index tree
- GLO-012
- GLO-012-sub-index
bounded-context: Systems42 method
agreed: false
stereotype: null
---

# Sub-index

**Definition.** A generated catalog file that lists only the requirements scoped to one [[DT-006-building-block|building block]], nested beneath the index of its enclosing building block so that the whole set forms a tree from a single root index.

**In context.** Replaces the single global `sys42/spec/index.md` for requirements, so a human or an LLM can open the relevant part of the spec directly ([[FR-022-hierarchical-sub-indexes|FR-022]], [[QR-003-sub-index-navigability|QR-003]]). The tree is logical (index files only); content type folders stay flat.

**Distinguish from.** The root index — lists project-wide types (goals, stakeholders, glossary, …) and links down into the sub-index tree.
