---
id: DT-006
type: domain-term
title: Building block
status: draft
created: 2026-10-13
updated: 2026-10-28
sources:
- '[[SRC-008-backlog-structuring-requirements]]'
- '[[SRC-014-dashboard-building-block]]'
related:
- '[[DT-007-building-block-level]]'
- '[[DT-008-req42-section]]'
- '[[DT-010-scope-building-block]]'
- '[[CON-004-architecture-documented-with-arc42]]'
- '[[FR-005-link-a-requirement-to-a-building-block]]'
- '[[FR-020-block-scoped-requirement-ids]]'
- '[[BB-001-dashboard]]'
- '[[DT-026-abstraction]]'
tags:
- domain-term
aliases:
- component
- Baustein
- block code
- GLO-006
- GLO-006-building-block
bounded-context: Systems42 method
agreed: false
stereotype: null
---

# Building block

**Definition.** A static structural unit of the system as defined in the arc42 building block view (arc42 section 5), shown as a blackbox at one [[DT-007-building-block-level|building-block level]] and refined into contained building blocks as a whitebox at the next.

**In context.** Building blocks are the static, technical structure of the system; requirements are its dynamic decomposition. A building block is therefore never a backlog hierarchy of its own but a **cross-reference** from requirements ([[FR-005-link-a-requirement-to-a-building-block|FR-005]]). The proposed block-scoped numbering scheme uses a short **block code**, for example `DASH`, in requirement IDs ([[FR-020-block-scoped-requirement-ids|FR-020]]). A code is not needed to link requirements to a block. [[BB-001-dashboard|Dashboard]] leaves it unset for now, as confirmed during capture (2026-10-28). Example: [[BB-001-dashboard|Dashboard]] is a top-level building block directly within [[CTX-001-systems42-scope|Systems42]]. Its `parent:` names the context; there is no enclosing Systems42 building-block page.

**Distinguish from.** [[DT-008-req42-section|req42 section]] — one of the 12 chapters of req42; must **not** be called a "building block" (human decision, 2026-10-13). *Component* — used in [[SRC-008-backlog-structuring-requirements|SRC-008]] as a synonym; the human confirmed it means a building block in the arc42 sense, so "building block" is canonical.

> [!note] Notes
> arc42 terminology (whitebox, blackbox, Level 1…n) per the arc42 template, which Systems42 uses in full ([[CON-004-architecture-documented-with-arc42|CON-004]]). The first documented Systems42 building block is [[BB-001-dashboard|Dashboard]].
