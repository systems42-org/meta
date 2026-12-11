---
id: DT-035
type: domain-term
title: Page template
status: draft
created: 2026-12-05
updated: 2026-12-11
sources: ["[[SRC-043-meta-directory-definitions]]"]
related: ["[[DR-044-types-and-stereotypes-hold-the-rules-templates-hold-only-the-page]]", "[[DT-027-metamodel]]", "[[DT-031-semantic-anchor]]"]
tags: [domain-term]
aliases: [template]
translations: {}
bounded-context: Systems42
agreed: false
stereotype:
---

# Page template

**Definition.** The skeleton of a new page: frontmatter fields and body sections for one content type, or for one stereotype of it, in one language.

**In context.** A new page is assembled from its type's template and its stereotype's template, never written by hand. Templates hold only the page. The rules for a type live in its [[DT-027-metamodel|metamodel]] type and stereotype pages ([[DR-044-types-and-stereotypes-hold-the-rules-templates-hold-only-the-page|DR-044]]). The metamodel check compares each template with its type.

**Distinguish from.**
- *Metamodel type*: what a type means, which fields it has and how it relates to others. The template is the empty page that follows from it.
- *[[DT-031-semantic-anchor|Semantic anchor]]*: a quality standard for a page's content. A template gives its structure.
