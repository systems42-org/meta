---
id: GLO-009
type: glossary-term
title: Goal level
status: draft
created: 2026-10-13
updated: 2026-10-13
sources: ["[[SRC-008-backlog-structuring-requirements]]"]
related: ["[[GLO-007-building-block-level]]", "[[GLO-010-scope-building-block]]", "[[GLO-011-backlog-axis]]", "[[FR-004-choose-the-hierarchy-vocabulary-per-project]]"]
tags: [glossary]
aliases: [use-case level, Cockburn level]
bounded-context: Systems42 method
agreed: false
stereotype:
---

# Goal level

**Definition.** Alistair Cockburn's measure of how high a use case's goal sits: cloud (very high summary), kite (summary), sea (user goal), fish (subfunction), clam (too low).

**In context.** In the Cockburn preset of the [[GLO-011-backlog-axis|backlog axis]], goal levels are the hierarchy levels, and every level is a use case ([[FR-004-choose-the-hierarchy-vocabulary-per-project|FR-004]]). Cloud- and kite-level use cases also cover what would otherwise be modelled as business processes; a separate business-process layer was rejected ([[FR-003-configurable-requirements-hierarchy|FR-003]]).

**Distinguish from.** The preset *Use Case → Activity → Subactivity* — only the top level is a use case; the levels below are steps of its flow ([[ISS-019-use-cases-folder-redundant|ISS-019]]). [[GLO-007-building-block-level|Building-block level]] / [[GLO-010-scope-building-block|scope building block]] — Cockburn's *scope* (what the system under discussion is), which is independent of the goal level (human confirmation, 2026-10-13).

> [!note] Notes
> The current use-case template offers `summary | user-goal | subfunction`, which maps to kite / sea / fish; cloud and clam are missing. Changing the template is a schema change.
