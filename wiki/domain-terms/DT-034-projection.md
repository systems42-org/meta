---
id: DT-034
type: domain-term
title: Projection
status: draft
created: 2026-12-05
updated: 2026-12-11
sources: ["[[SRC-043-meta-directory-definitions]]"]
related: ["[[DR-018-projections-from-typed-edges]]", "[[DT-027-metamodel]]", "[[DT-012-sub-index]]"]
tags: [domain-term]
aliases: []
translations: {}
bounded-context: Systems42
agreed: false
stereotype:
---

# Projection

**Definition.** A view computed from the typed pages and their links instead of being stored as a page, such as the story map, the context diagram, the terminology graph, the entity diagram, the white box of a building block and the deployment diagram.

**In context.** The [[DT-027-metamodel|metamodel]] defines each projection and the pages it reads ([[DR-018-projections-from-typed-edges|DR-018]]). The dashboard computes it on every view, so it reflects the current pages.

**Distinguish from.**
- *Diagram page*: a stored page with one diagram in a text syntax. A diagram page never draws what a projection already shows.
- *[[DT-012-sub-index|Sub-index]]*: a generated list of pages, not a view of their relations.
