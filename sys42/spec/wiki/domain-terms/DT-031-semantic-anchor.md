---
id: DT-031
type: domain-term
title: Semantic anchor
status: draft
created: 2026-12-05
updated: 2026-12-11
sources: ["[[SRC-043-meta-directory-definitions]]"]
related: ["[[DT-027-metamodel]]", "[[DT-035-page-template]]", "[[DT-028-rule]]", "[[DR-004-semantic-anchors]]"]
tags: [domain-term]
aliases: [anchor]
translations: {}
bounded-context: Systems42
agreed: false
stereotype:
---

# Semantic anchor

**Definition.** A well-known methodological standard that pages and templates cite by name instead of restating it, because the name alone calls up the method for both humans and LLMs. The concept and a public catalogue come from Ralf D. Müller: [Semantic Anchors](https://github.com/LLM-Coding/Semantic-Anchors). Systems42 uses, for example, [[SMART]], [[PAM]], the [[user-story-format]], [[INVEST]], [[MoSCoW]], [[MADR]] and the umbrella framework [[req42]].

**In context.** Systems42 keeps the anchors it uses in its method, one page each. They are method knowledge, not domain knowledge: authored, stable, never captured ([[DR-004-semantic-anchors|DR-004]]). Capture and Inspect check pages against a semantic anchor's checklist and flag misfits for a human. They never block or rewrite.

**Distinguish from.**
- *[[DT-027-metamodel|Metamodel]]*: defines types, relations and projections. A semantic anchor defines a standard their content should meet.
- *[[DT-035-page-template|Page template]]*: the structure of a page. A semantic anchor is a quality standard for its content.
- *[[DT-028-rule|Rule]]*: a check Inspect runs. A rule may cite a semantic anchor but is not one.
