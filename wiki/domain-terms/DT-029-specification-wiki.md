---
id: DT-029
type: domain-term
title: Specification wiki
status: draft
created: 2026-12-05
updated: 2026-12-05
sources: ["[[SRC-043-meta-directory-definitions]]"]
related: ["[[DT-001-living-spec]]", "[[DT-002-starter-kit]]", "[[DT-027-metamodel]]", "[[CON-003-systems42-is-built-with-systems42]]"]
tags: [domain-term]
aliases: [spec wiki, wiki]
translations: {de: Spezifikations-Wiki}
bounded-context: Systems42 method
agreed: false
stereotype:
parent: []
source-of-truth:
attributes: []
relationships:
  - {to: "[[DT-030-source-layer]]", label: "captures from", kind: association}
  - {to: "[[DT-027-metamodel]]", label: "governed by", kind: association}
---

# Specification wiki

**Definition.** The three-layer repository structure that implements a [[DT-001-living-spec|living spec]]: `raw/` (immutable human-owned sources), `wiki/` (agent-maintained typed pages), and the schema layer (`_system/`, `_templates/`). Based on the Karpathy LLM-wiki pattern.

**In context.** A project's specification wiki is what the [[DT-002-starter-kit|Starter Kit]] creates. The `wiki/` directory holds the structured specification pages; `raw/` holds provenance; the schema layer governs how capture and maintenance work. Together they form the single source of truth for requirements and architecture.

**Distinguish from.**
- *[[DT-001-living-spec|Living Spec]]*: the abstract concept of a specification that stays current. The specification wiki is the concrete structure that implements it.
- *[[DT-027-metamodel|Metamodel]]*: one part of the schema layer. The specification wiki includes the metamodel, templates, anchors, and workflows.
- *wiki/*: one of the three layers (the structured content), not the whole pattern.
