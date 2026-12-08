---
id: FR-003
type: functional-requirement
title: Configurable requirements hierarchy
status: draft
created: 2026-10-13
updated: 2026-12-08
sources: ["[[SRC-007-team-meeting-2026-10-12]]", "[[SRC-008-backlog-structuring-requirements]]", "[[SRC-009-additional-requirement-types]]", "[[SRC-012-functional-requirement-level-and-notation]]"]
related: ["[[DR-012-functional-requirement-stereotypes]]", "[[FR-006-architecture-documentation-arc42]]", "[[STK-002-requirements-engineers]]", "[[STK-003-product-owners]]", "[[ISS-017-id-allocation-across-parallel-branches]]", "[[CON-004-architecture-documented-with-arc42]]", "[[DT-011-backlog-axis]]", "[[ISS-019-use-cases-folder-redundant]]", "[[FR-020-block-scoped-requirement-ids]]", "[[FR-022-hierarchical-sub-indexes]]", "[[FR-023-requirements-schemas]]", "[[DT-015-requirements-schema]]"]
tags: [functional-requirement]
stereotype: agile
level: feature
parent: []
priority: Must
lane: backbone
order:
goal: ["[[GOAL-002-reliable-specifications-faster]]", "[[GOAL-005-fast-adoption]]"]
---

# Configurable requirements hierarchy

## Story

As a [[STK-002-requirements-engineers|requirements engineer]] I want **to
structure the requirements of a project as a hierarchy of two to four levels,
named in the vocabulary my team already uses**, so that **the spec reads in the
team's own terms and every level can be tied to the architecture**.

**PROBLEM / GOAL**

Today the backlog has one fixed hierarchy, `epic | feature | story`
([[DR-012-functional-requirement-stereotypes|DR-012]]). Teams decompose
requirements differently: Epic → Feature → Story (agile, Jira-style),
Use Case → Activity → Subactivity, Bounded Context → …, or terms of their own
(e.g. for iSAQB curriculum requirements). Forcing one vocabulary costs adoption
and pushes teams to translate.

**Refinement from [[SRC-008-backlog-structuring-requirements|SRC-008]]** (human-confirmed 2026-10-13; updated by [[SRC-012-functional-requirement-level-and-notation|SRC-012]]).
- The chosen requirement hierarchy uses the ordered levels of its [[DT-013-requirement-stereotype|requirement stereotype]]: **2–4 levels, default 3, Epic → Feature → Story** (req42 section 04). The stereotype defines available levels; the `parent:` graph records refinement and may skip a level.
- Shipped requirement stereotypes include **Agile** (`epic`, `feature`, `story`), **Cockburn use case** (`kite`, `sea`, `fish`), **EARS** (`feature`, `requirement`) and **prose** (`feature`, `requirement`). Whether Activity Models remain stored or Activity Diagrams become projections remains open on [[ISS-019-use-cases-folder-redundant|ISS-019]].
- Items on another vocabulary stay available and linked ("realized by"); the setting decides which hierarchy the backlog and story map project along.
- A separate business-process layer (e.g. ARIS-style) was considered and **rejected** as unnecessary complexity: cloud/kite-level use cases cover business processes.
- Prerequisite: an arc42 building block view ([[CON-004-architecture-documented-with-arc42|CON-004]], [[FR-007-record-the-level-1-building-block-view|FR-007]]).

**Success metric(s).** A project can switch its hierarchy vocabulary and level
count by configuration alone, without editing templates or renaming pages.

**Scope.** in: a hierarchy of 2–4 levels supplied by the selected requirement stereotype;
linking any level to architecture building blocks; adjusting stereotype levels
later while preserving requirement placement. · out: an arc42 building block as a decomposition axis of its own
(it is a link target, see [[FR-005-link-a-requirement-to-a-building-block|FR-005]]).

## Hierarchy

- **Parent:** none.
- **Children:** [[FR-004-choose-the-hierarchy-vocabulary-per-project|FR-004]],
  [[FR-005-link-a-requirement-to-a-building-block|FR-005]],
  [[FR-019-inherit-the-stereotype-from-the-parent-requirement|FR-019]].
- **Related features** from the same source: [[FR-020-block-scoped-requirement-ids|FR-020]]
  (IDs per building block), [[FR-022-hierarchical-sub-indexes|FR-022]] (sub-indexes).
- **Related feature:** [[FR-023-requirements-schemas|FR-023]] defines the
  requirement stereotypes and their ordered levels.

> [!note] Relation to req42
> req42 section 04 structures the backlog as Epics → Features → User Stories; that stays the default. The [[req42]] anchor's mapping lists use cases under section 05 (Supporting Models). The human confirmed during this capture that a use case **is** a functional requirement (section 04), written with the use-case stereotype; Activity Models versus Activity Diagrams remain open on [[ISS-019-use-cases-folder-redundant|ISS-019]].

> [!note] Open points
> - Decided at the team meeting of 2026-10-12, priority Must confirmed by the
>   human during capture (2026-10-13).
> - Implementing it supersedes the fixed stereotype of
>   [[DR-012-functional-requirement-stereotypes|DR-012]] and changes the
>   functional-requirement template — a schema change, delivered by PR.
> - Refined by [[SRC-008-backlog-structuring-requirements|SRC-008]] (2026-10-13):
>   presets, 2–4 levels, rejected business-process layer, one scope building
>   block per use case ([[FR-005-link-a-requirement-to-a-building-block|FR-005]]).
> - The selected model is recorded in draft [[DR-038-functional-requirement-notations-and-levels|DR-038]]; schema/template implementation remains a follow-up to that decision. Activity Model storage versus Activity Diagram projection remains open on [[ISS-019-use-cases-folder-redundant|ISS-019]]. The wording change "building blocks" → [[DT-008-req42-section|req42 sections]] was done on 2026-10-13 in its own PR.
> - The same meeting floated "no IDs for requirements, tree structure instead".
>   That is an idea under discussion, not a decision — recorded on
>   [[ISS-017-id-allocation-across-parallel-branches|ISS-017]].
