---
id: DT-013
type: domain-term
title: Requirement stereotype
status: draft
created: 2026-10-15
updated: 2026-12-08
sources:
- '[[SRC-009-additional-requirement-types]]'
- '[[SRC-012-functional-requirement-level-and-notation]]'
related:
- '[[DT-015-requirements-schema]]'
- '[[DT-016-ears-requirement]]'
- '[[DT-017-report-brief]]'
- '[[DT-019-metric-definition]]'
- '[[DT-011-backlog-axis]]'
- '[[FR-023-requirements-schemas]]'
- '[[FR-019-inherit-the-stereotype-from-the-parent-requirement]]'
- '[[DR-044-types-and-stereotypes-hold-the-rules-templates-hold-only-the-page]]'
tags:
- domain-term
aliases:
- stereotype
- requirement notation
- notation
- GLO-013
- GLO-013-requirement-notation
- DT-013-requirement-notation
bounded-context: Systems42 method
agreed: true
stereotype: null
---

# Requirement stereotype

**Definition.** The form and ordered levels in which a functional requirement is written: Agile story, Cockburn use case, [[DT-016-ears-requirement|EARS sentence]], prose with acceptance criteria, or [[DT-017-report-brief|report brief]] with [[DT-019-metric-definition|metric definitions]]. Each requirement records its stereotype in `stereotype:` and one of that stereotype's levels in `level:`. Older pages call it *notation*. The human renamed the term on 2026-12-08, after [[DR-044-types-and-stereotypes-hold-the-rules-templates-hold-only-the-page|DR-044]] had already renamed the field.

**In context.** Each stereotype is chosen to make one kind of gap visible to a reader who will not ask back, such as an AI agent ([[SRC-009-additional-requirement-types|SRC-009]]). A project supplies a default stereotype, and a requirement takes its parent's stereotype by default ([[FR-019-inherit-the-stereotype-from-the-parent-requirement|FR-019]]); Capture may use an explicitly chosen stereotype on an individual requirement instead ([[FR-023-requirements-schemas|FR-023]]).

**Distinguish from.**
- *Content type*: one of the wiki's page types (FR, QR, UC, …). A stereotype is how a functional requirement is written, not which page type holds it. "Type" stays reserved for content types.
- *Domain-term stereotype*: entity, value object or sum type. The same metamodel mechanism on another type. This term means the stereotypes of the functional requirement only.
- *Style*: a variant within a stereotype, e.g. a Cockburn-style use case.
- *Schema layer*: the wiki's rules and templates, defined by `AGENTS.md`, `_templates/` and `_system/`. "Requirements schema" is a synonym for requirement stereotype, not a separate project configuration bundle.
