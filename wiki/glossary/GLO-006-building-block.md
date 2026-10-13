---
id: GLO-006
type: glossary-term
title: Building block
status: draft
created: 2026-10-13
updated: 2026-10-13
sources: ["[[SRC-008-backlog-structuring-requirements]]"]
related: ["[[GLO-007-building-block-level]]", "[[GLO-008-req42-section]]", "[[GLO-010-scope-building-block]]", "[[CON-004-architecture-documented-with-arc42]]", "[[FR-005-link-a-requirement-to-a-building-block]]", "[[FR-020-block-scoped-requirement-ids]]"]
tags: [glossary]
aliases: [component, Baustein, block code]
bounded-context: Systems42 method
agreed: false
stereotype:
---

# Building block

**Definition.** A static structural unit of the system as defined in the arc42 building block view (arc42 section 5), shown as a blackbox at one [[GLO-007-building-block-level|building-block level]] and refined into contained building blocks as a whitebox at the next.

**In context.** Building blocks are the static, technical structure of the system; requirements are its dynamic decomposition. A building block is therefore never a backlog hierarchy of its own but a **cross-reference** from requirements ([[FR-005-link-a-requirement-to-a-building-block|FR-005]]). Each building block that scopes requirements carries a short **block code** (e.g. `DASH` for the Dashboard) used in block-scoped IDs ([[FR-020-block-scoped-requirement-ids|FR-020]]). Example: Systems42 as a whole at Level 1; "Dashboard" as a contained building block at Level 2.

**Distinguish from.** [[GLO-008-req42-section|req42 section]] — one of the 12 chapters of req42; must **not** be called a "building block" (human decision, 2026-10-13). *Component* — used in [[SRC-008-backlog-structuring-requirements|SRC-008]] as a synonym; the human confirmed it means a building block in the arc42 sense, so "building block" is canonical.

> [!note] Notes
> arc42 terminology (whitebox, blackbox, Level 1…n) per the arc42 template, which Systems42 uses in full ([[CON-004-architecture-documented-with-arc42|CON-004]]). No building-block view of Systems42 exists in the wiki yet.
