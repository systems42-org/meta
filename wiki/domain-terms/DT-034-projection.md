---
id: DT-034
type: domain-term
title: Projection
status: draft
created: 2026-12-05
updated: 2026-12-05
sources: ["[[SRC-043-meta-directory-definitions]]"]
related: ["[[DT-027-metamodel]]", "[[DR-018-projections-from-typed-edges]]", "[[DR-013-data-flows-as-edges-context-diagram-as-projection]]"]
tags: [domain-term]
aliases: [derived view]
translations: {de: Projektion}
bounded-context: Systems42 method
agreed: false
stereotype:
parent: []
source-of-truth:
attributes: []
relationships:
  - {to: "[[DT-027-metamodel]]", label: "defined in", kind: association}
---

# Projection

**Definition.** A derived view that is computed from the typed pages in `wiki/`, not stored as its own page. Defined in `_system/metamodel/projections/`. Examples: the story map, context diagram, terminology graph, entity diagram, and deployment diagram.

**In context.** Projections are views, not data ([[DR-018-projections-from-typed-edges|DR-018]]). The dashboard reads the projection definitions to know what to compute and from which pages. Because projections are generated, they never go stale — they always reflect the current state of the wiki.

**Distinguish from.**
- *Diagram* (`wiki/diagrams/`): a stored page with a text-syntax code block. Some diagrams are hand-maintained; projections are always computed.
- *[[DT-012-sub-index|Sub-index]]*: a generated catalog, not a visual view.
