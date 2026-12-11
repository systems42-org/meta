---
id: DT-015
type: domain-term
title: Requirements schema
status: draft
created: 2026-10-15
updated: 2026-12-11
sources:
- '[[SRC-009-additional-requirement-types]]'
- '[[SRC-012-functional-requirement-level-and-notation]]'
related:
- '[[DT-013-requirement-stereotype]]'
- '[[DT-011-backlog-axis]]'
- '[[DT-006-building-block]]'
- '[[FR-023-requirements-schemas]]'
- '[[FR-004-choose-the-hierarchy-vocabulary-per-project]]'
- '[[FR-019-inherit-the-stereotype-from-the-parent-requirement]]'
tags:
- domain-term
aliases:
- requirements schema
- requirement schema
- GLO-015
- GLO-015-requirements-schema
bounded-context: Systems42 method
agreed: true
stereotype: null
---

# Requirements schema

**Definition.** Synonym for [[DT-013-requirement-stereotype|requirement stereotype]]. Use *requirement stereotype* as the canonical term.

**In context.** Older pages used *requirements schema* for a configured bundle of hierarchy vocabulary and requirement stereotype. The current model treats the requirement stereotype as the single choice: each stereotype defines its levels and writing form, and a project selects a default that a requirement passes on to its children ([[FR-023-requirements-schemas|FR-023]]). The default is Agile: Epic → Feature → Story, written as user stories.

**Distinguish from.** The wiki's *schema layer* (the method in `sys42/method/`: schema, templates, anchors) is its rulebook. Use *requirement stereotype* for the format and levels of functional requirements.
