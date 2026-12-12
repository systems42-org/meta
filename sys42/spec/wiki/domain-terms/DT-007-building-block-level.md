---
id: DT-007
type: domain-term
title: Building-block level
status: draft
created: 2026-10-13
updated: 2026-12-08
sources:
- '[[SRC-008-backlog-structuring-requirements]]'
- '[[SRC-012-functional-requirement-level-and-notation]]'
- '[[SRC-014-dashboard-building-block]]'
- '[[SRC-015-dashboard-scope-and-traceability-review]]'
related:
- '[[DT-006-building-block]]'
- '[[DT-010-scope-building-block]]'
- '[[DT-009-goal-level]]'
- '[[FR-022-hierarchical-sub-indexes]]'
- '[[BB-001-dashboard]]'
tags:
- domain-term
aliases:
- zoom level
- level
- GLO-007
- GLO-007-building-block-level
bounded-context: Systems42 method
agreed: false
stereotype: null
---

# Building-block level

**Definition.** The refinement depth of the arc42 building block view: Level 1 shows the whole system as a whitebox of its top-level [[DT-006-building-block|building blocks]], and each further level opens one of those blackboxes as a whitebox.

**In context.** A use case may select a building block at any level as its [[DT-010-scope-building-block|scope]], or name the context for the whole system. The level also determines how the [[DT-012-sub-index|sub-index]] tree is nested ([[FR-022-hierarchical-sub-indexes|FR-022]]). In the stored block tree, [[BB-001-dashboard|Dashboard]] is a level-1 block because its `parent:` is [[CTX-001-systems42-scope|the Systems42 context]]. A child block would be level 2. The context itself is the system boundary, not an additional block node.

**Distinguish from.** [[DT-009-goal-level|Goal level]] — Cockburn's height of a use-case goal (cloud … clam). A requirement's stereotype-defined `level:` is also different: it is stored on the requirement and is not derived from either the building-block tree or the `parent:` graph ([[SRC-012-functional-requirement-level-and-notation|SRC-012]]).
