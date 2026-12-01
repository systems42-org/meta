---
id: DT-027
type: domain-term
title: Metamodel
status: draft
created: 2026-12-01
updated: 2026-12-01
sources: ["[[SRC-042-requirements-for-types-and-templates]]"]
related: ["[[DR-035-explicit-metamodel]]", "[[DT-013-requirement-notation]]", "[[DT-015-requirements-schema]]", "[[BB-002-metamodel]]", "[[FR-041-check-the-metamodel-for-consistency]]"]
tags: [domain-term]
aliases: [metamodel]
bounded-context: Systems42 method
agreed: false
stereotype:
parent: []
source-of-truth:
attributes: []
relationships: []
---

# Metamodel

**Definition.** The explicit model of the Systems42 method: its content types, relations, frameworks and notations, one page each, together with the page templates.

**In context.** Maintainers change the method by changing the metamodel ([[FR-040-evolve-the-method|FR-040]]). Tools and agents read it to know what a page of a type looks like and which rules apply. [[DR-035-explicit-metamodel|DR-035]] made it explicit.

**Distinguish from.**
- *Schema layer*: the wiki's whole rulebook (`AGENTS.md`, templates, anchors, metamodel). The metamodel is part of it.
- *[[DT-013-requirement-notation|Requirement notation]]*: one element of the metamodel, the format and levels of functional requirements.
- *Domain model*: the terms and relationships of a project's own domain, not of the method.
