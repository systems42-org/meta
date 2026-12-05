---
id: DT-031
type: domain-term
title: Anchor
status: draft
created: 2026-12-05
updated: 2026-12-05
sources: ["[[SRC-043-meta-directory-definitions]]"]
related: ["[[DR-004-semantic-anchors]]", "[[DT-027-metamodel]]", "[[DT-029-specification-wiki]]"]
tags: [domain-term]
aliases: [semantic anchor]
translations: {de: Anker}
bounded-context: Systems42 method
agreed: false
stereotype:
parent: []
source-of-truth:
attributes: []
relationships: []
---

# Anchor

**Definition.** A reusable methodological standard kept in `_system/anchors/`: goal frames ([[SMART]], [[PAM]]), the [[user-story-format]], story quality ([[INVEST]]), prioritization ([[MoSCoW]]), decision records ([[MADR]]), and the umbrella framework [[req42]]. Method knowledge, not domain knowledge — stable, authored, never captured.

**In context.** Templates and wiki pages cite anchors by alias rather than restating their definitions ([[DR-004-semantic-anchors|DR-004]]). When the agent applies a standard (e.g. checking a goal against SMART), it references the anchor. Enforcement is advisory: the agent flags misfits and raises an Issue, but never blocks or silently rewrites.

**Distinguish from.**
- *[[DT-027-metamodel|Metamodel]]*: defines types, relations, and projections. Anchors define the standards those types must meet.
- *[[DT-035-page-template|Page template]]*: the structural blueprint for a page. An anchor is the quality checklist applied to its content.
- *[[DT-028-rule|Rule]]*: a check Inspect runs. Rules can reference anchors but are not anchors themselves.
