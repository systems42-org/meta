---
id: GLO-015
type: glossary-term
title: Requirements schema
status: draft
created: 2026-10-15
updated: 2026-10-15
sources: ["[[SRC-009-additional-requirement-types]]"]
related: ["[[GLO-013-requirement-notation]]", "[[GLO-011-backlog-axis]]", "[[GLO-006-building-block]]", "[[FR-023-requirements-schemas]]", "[[FR-004-choose-the-hierarchy-vocabulary-per-project]]", "[[FR-019-choose-a-hierarchy-per-building-block]]"]
tags: [glossary]
aliases: [requirement schema]
bounded-context: Systems42 method
agreed: false
stereotype:
---

# Requirements schema

**Definition.** The configured bundle of a [[GLO-011-backlog-axis|backlog axis]] (hierarchy levels) and a [[GLO-013-requirement-notation|requirement notation]] that a project, or one [[GLO-006-building-block|building block]], uses for its functional requirements. The planned schemas are agile, use case, EARS, prose and data.

**In context.** Usually one requirements schema holds for the whole project. A building block may use a different one, e.g. the data schema for "Reporting" ([[FR-019-choose-a-hierarchy-per-building-block|FR-019]]). Choosing the hierarchy vocabulary ([[FR-004-choose-the-hierarchy-vocabulary-per-project|FR-004]]) and choosing the notation are one setting, not two (human, 2026-10-15). The default is the agile schema: Epic → Feature → Story, written as user stories.

**Distinguish from.**
- The wiki's *schema layer* (`CLAUDE.md`, `_templates/`, `_system/anchors/`): the whole rulebook. A requirements schema is the part of it a project selects.
- *Style*: a variant within one notation, e.g. Cockburn style for use cases ([[GLO-013-requirement-notation|GLO-013]]).
