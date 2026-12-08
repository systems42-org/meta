---
id: DT-011
type: domain-term
title: Backlog axis
status: draft
created: 2026-10-13
updated: 2026-12-08
sources:
- '[[SRC-008-backlog-structuring-requirements]]'
- '[[SRC-009-additional-requirement-types]]'
- '[[SRC-012-functional-requirement-level-and-notation]]'
related:
- '[[DT-009-goal-level]]'
- '[[DT-006-building-block]]'
- '[[FR-004-choose-the-hierarchy-vocabulary-per-project]]'
- '[[FR-019-inherit-the-stereotype-from-the-parent-requirement]]'
- '[[DT-015-requirements-schema]]'
- '[[DT-013-requirement-stereotype]]'
tags:
- domain-term
aliases:
- structuring axis
- decomposition hierarchy
- GLO-011
- GLO-011-backlog-axis
bounded-context: Systems42 method
agreed: false
stereotype: null
---

# Backlog axis

**Definition.** The hierarchy along which functional requirements are refined through `parent:` links and projected. A selected [[DT-013-requirement-stereotype|requirement stereotype]] supplies the ordered vocabulary of levels; by default that is **Epic → Feature → Story** (req42 section 04).

**In context.** A project's requirement stereotype, or the one a requirement takes from its parent, defines the levels available for its requirements ([[FR-003-configurable-requirements-hierarchy|FR-003]], [[FR-004-choose-the-hierarchy-vocabulary-per-project|FR-004]], [[FR-019-inherit-the-stereotype-from-the-parent-requirement|FR-019]]). The level recorded on a requirement is independent of its depth in the `parent:` graph; levels can be skipped ([[FR-023-requirements-schemas|FR-023]]).

**Distinguish from.** [[DT-007-building-block-level|Building-block level]] is structural depth in the architecture tree. Requirement `level:` is a stereotype-defined property, while the parent graph expresses refinement.
