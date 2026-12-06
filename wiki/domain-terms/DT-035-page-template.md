---
id: DT-035
type: domain-term
title: Page template
status: draft
created: 2026-12-05
updated: 2026-12-05
sources: ["[[SRC-043-meta-directory-definitions]]"]
related: ["[[DT-027-metamodel]]", "[[DT-029-specification-wiki]]"]
tags: [domain-term]
aliases: [template]
translations: {de: Seitenvorlage}
bounded-context: Systems42 method
agreed: false
stereotype:
parent: []
source-of-truth:
attributes: []
relationships:
  - {to: "[[DT-027-metamodel]]", label: "validated by", kind: association}
---

# Page template

**Definition.** A file in `_templates/`, one per content type, that defines the YAML frontmatter schema and body structure. Every new wiki page is created from its matching template.

**In context.** Templates ensure structural consistency: all pages of the same type carry the same fields. The [[DT-027-metamodel|metamodel]] validates against templates, and agents use them to create well-formed pages. The linter (`metamodel-lint.py`) checks that templates match the metamodel's type definitions.

**Distinguish from.**
- *[[DT-027-metamodel|Metamodel]] type definition* (`_system/metamodel/types/`): the authoritative specification of a type's fields and constraints. The template is the working blueprint derived from it.
- *[[DT-031-anchor|Anchor]]*: a quality standard for content. A template defines structure; an anchor defines quality.
