---
id: GLO-007
type: glossary-term
title: Building-block level
status: draft
created: 2026-10-13
updated: 2026-10-27
sources: ["[[SRC-008-backlog-structuring-requirements]]", "[[SRC-012-functional-requirement-level-and-notation]]"]
related: ["[[GLO-006-building-block]]", "[[GLO-010-scope-building-block]]", "[[GLO-009-goal-level]]", "[[FR-022-hierarchical-sub-indexes]]"]
tags: [glossary]
aliases: [zoom level, level]
bounded-context: Systems42 method
agreed: false
stereotype:
---

# Building-block level

**Definition.** The refinement depth of the arc42 building block view: Level 1 shows the whole system as a whitebox of its top-level [[GLO-006-building-block|building blocks]], and each further level opens one of those blackboxes as a whitebox.

**In context.** The level determines which building block acts as "the system" for a use case ([[GLO-010-scope-building-block|scope building block]]) and how the [[GLO-012-sub-index|sub-index]] tree is nested ([[FR-022-hierarchical-sub-indexes|FR-022]]). Example: Systems42 at Level 1, the Dashboard at Level 2, its tiles at Level 3.

**Distinguish from.** [[GLO-009-goal-level|Goal level]] — Cockburn's height of a use-case goal (cloud … clam). A requirement's notation-defined `level:` is also different: it is stored on the requirement and is not derived from either the building-block tree or the `parent:` graph ([[SRC-012-functional-requirement-level-and-notation|SRC-012]]).
