---
id: DT-013
type: domain-term
title: Requirement notation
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
tags:
- domain-term
aliases:
- notation
- GLO-013
- GLO-013-requirement-notation
bounded-context: Systems42 method
agreed: true
stereotype: null
---

# Requirement notation

**Definition.** The form and ordered levels in which a functional requirement is written: Agile story, Cockburn use case, [[DT-016-ears-requirement|EARS sentence]], prose with acceptance criteria, or [[DT-017-report-brief|report brief]] with [[DT-019-metric-definition|metric definitions]]. Each requirement records its notation and one of that notation's levels.

**In context.** Each notation is chosen to make one kind of gap visible to a reader who will not ask back, such as an AI agent ([[SRC-009-additional-requirement-types|SRC-009]]). A project supplies a default notation, and a requirement takes its parent's notation by default ([[FR-019-inherit-the-stereotype-from-the-parent-requirement|FR-019]]); Capture may use an explicitly chosen notation on an individual requirement instead ([[FR-023-requirements-schemas|FR-023]]).

**Distinguish from.**
- *Content type*: one of the wiki's page types (FR, QR, UC, …). A notation is how a functional requirement is written, not which page type holds it. "Type" stays reserved for content types.
- *Style*: a variant within a notation, e.g. a Cockburn-style use case.
- *Schema layer*: the wiki's rules and templates, defined by `AGENTS.md`, `_templates/` and `_system/`. "Requirements schema" is a synonym for requirement notation, not a separate project configuration bundle.
