---
id: GLO-013
type: glossary-term
title: Requirement notation
status: draft
created: 2026-10-15
updated: 2026-10-27
sources: ["[[SRC-009-additional-requirement-types]]", "[[SRC-012-functional-requirement-level-and-notation]]"]
related: ["[[GLO-015-requirements-schema]]", "[[GLO-016-ears-requirement]]", "[[GLO-017-report-brief]]", "[[GLO-019-metric-definition]]", "[[GLO-011-backlog-axis]]", "[[FR-023-requirements-schemas]]"]
tags: [glossary]
aliases: [notation, requirements schema, requirement schema]
bounded-context: Systems42 method
agreed: true
stereotype:
---

# Requirement notation

**Definition.** The form and ordered levels in which a functional requirement is written: Agile story, Cockburn use case, [[GLO-016-ears-requirement|EARS sentence]], prose with acceptance criteria, or [[GLO-017-report-brief|report brief]] with [[GLO-019-metric-definition|metric definitions]]. Each requirement records its notation and one of that notation's levels.

**In context.** Each notation is chosen to make one kind of gap visible to a reader who will not ask back, such as an AI agent ([[SRC-009-additional-requirement-types|SRC-009]]). A project or [[GLO-006-building-block|Building Block]] supplies a default notation; Capture may use an explicitly chosen notation on an individual requirement instead ([[FR-023-requirements-schemas|FR-023]]).

**Distinguish from.**
- *Content type*: one of the wiki's page types (FR, QR, UC, …). A notation is how a functional requirement is written, not which page type holds it. "Type" stays reserved for content types.
- *Style*: a variant within a notation, e.g. a Cockburn-style use case.
- *Schema layer*: the wiki's rules and templates, defined by `AGENTS.md`, `_templates/` and `_system/`. "Requirements schema" is a synonym for requirement notation, not a separate project configuration bundle.
