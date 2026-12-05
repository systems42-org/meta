---
id: DT-030
type: domain-term
title: Source layer
status: draft
created: 2026-12-05
updated: 2026-12-05
sources: ["[[SRC-043-meta-directory-definitions]]"]
related: ["[[DT-029-specification-wiki]]", "[[DT-003-capture]]", "[[DR-008-raw-inbox-ingested-archive]]"]
tags: [domain-term]
aliases: [raw layer, source inbox, raw]
translations: {de: Quellschicht}
bounded-context: Systems42 method
agreed: false
stereotype:
parent: []
source-of-truth:
attributes: []
relationships:
  - {to: "[[DT-029-specification-wiki]]", label: "feeds", kind: association}
---

# Source layer

**Definition.** The human-owned, immutable layer of the specification wiki (`raw/`). It holds original source material — interview notes, transcripts, specs, emails, diagrams — that the agent reads but never edits.

**In context.** The source layer is the starting point of every [[DT-003-capture|capture]]. Its top level is an inbox for new, not-yet-captured sources ([[DR-008-raw-inbox-ingested-archive|DR-008]]); once captured, originals move to `raw/ingested/`. Agent-authored provenance records live in `raw/sources/`. Every claim in the wiki traces back to a source here.

**Distinguish from.**
- *wiki/*: the structured, interlinked output. The source layer is input; the wiki is the processed knowledge.
- *Provenance record* (`raw/sources/`): a slim metadata file the agent writes about a source. The source itself is the original in `raw/` or `raw/ingested/`.
