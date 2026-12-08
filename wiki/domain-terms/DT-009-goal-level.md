---
id: DT-009
type: domain-term
title: Goal level
status: draft
created: 2026-10-13
updated: 2026-12-08
sources:
- '[[SRC-008-backlog-structuring-requirements]]'
- '[[SRC-012-functional-requirement-level-and-notation]]'
related:
- '[[DT-007-building-block-level]]'
- '[[DT-010-scope-building-block]]'
- '[[DT-011-backlog-axis]]'
- '[[FR-004-choose-the-hierarchy-vocabulary-per-project]]'
tags:
- domain-term
aliases:
- use-case level
- Cockburn level
- GLO-009
- GLO-009-goal-level
bounded-context: Systems42 method
agreed: false
stereotype: null
---

# Goal level

**Definition.** Alistair Cockburn's measure of how high a use case's goal sits: cloud (very high summary), kite (summary), sea (user goal), fish (subfunction), clam (too low).

**In context.** The use-case stereotype currently offers `kite`, `sea`, and `fish` as levels, with each level represented by a use case ([[FR-004-choose-the-hierarchy-vocabulary-per-project|FR-004]], [[FR-023-requirements-schemas|FR-023]]). Cloud and clam remain Cockburn goal-level terms but are not levels in this stereotype. A requirement's `level:` is a property defined by its stereotype, independent of depth in the `parent:` graph ([[SRC-012-functional-requirement-level-and-notation|SRC-012]]).

**Distinguish from.** The preset *Use Case → Activity → Subactivity* — only the top level is a use case; the levels below are steps of its flow ([[ISS-019-use-cases-folder-redundant|ISS-019]]). [[DT-007-building-block-level|Building-block level]] / [[DT-010-scope-building-block|scope building block]] — Cockburn's *scope* (what the system under discussion is), which is independent of the goal level (human confirmation, 2026-10-13).

> [!note] Notes
> The current use-case template's `summary | user-goal | subfunction` maps to `kite | sea | fish`. Activity Model storage versus Activity Diagram projection remains open on [[ISS-019-use-cases-folder-redundant|ISS-019]].
