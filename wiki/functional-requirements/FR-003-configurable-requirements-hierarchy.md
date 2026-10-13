---
id: FR-003
type: functional-requirement
title: Configurable requirements hierarchy
status: draft
created: 2026-10-13
updated: 2026-10-13
sources: ["[[SRC-007-team-meeting-2026-10-12]]"]
related: ["[[0012-functional-requirement-stereotypes]]", "[[FR-006-architecture-documentation-arc42]]", "[[STK-002-requirements-engineers]]", "[[STK-003-product-owners]]", "[[ISS-017-id-allocation-across-parallel-branches]]"]
tags: [functional-requirement]
stereotype: feature
parent: []
priority: Must
release: backlog
lane: backbone
order:
goal: ["[[GOAL-002-reliable-specifications-faster]]", "[[GOAL-005-fast-adoption]]"]
---

# Configurable requirements hierarchy

## Story

As a [[STK-002-requirements-engineers|requirements engineer]] I want **to
structure the requirements of a project as a hierarchy of three to four levels,
named in the vocabulary my team already uses**, so that **the spec reads in the
team's own terms and every level can be tied to the architecture**.

**PROBLEM / GOAL**

Today the backlog has one fixed hierarchy, `epic | feature | story`
([[0012-functional-requirement-stereotypes|ADR-0012]]). Teams decompose
requirements differently: Epic → Feature → Story (agile, Jira-style),
Use Case → Activity → Subactivity, Bounded Context → …, or terms of their own
(e.g. for iSAQB curriculum requirements). Forcing one vocabulary costs adoption
and pushes teams to translate.

**Success metric(s).** A project can switch its hierarchy vocabulary and level
count by configuration alone, without editing templates or renaming pages.

**Scope.** in: a hierarchy of 3–4 levels; per-project (per-instance) choice of
level names; linking any level to an architecture building block; adjusting the
levels later. · out: an arc42 building block as a decomposition axis of its own
(it is a link target, see [[FR-005-link-a-requirement-to-a-building-block|FR-005]]).

## Hierarchy

- **Parent:** none.
- **Children:** [[FR-004-choose-the-hierarchy-vocabulary-per-project|FR-004]],
  [[FR-005-link-a-requirement-to-a-building-block|FR-005]].

> [!note] Open points
> - Decided at the team meeting of 2026-10-12, priority Must confirmed by the
>   human during capture (2026-10-13).
> - Implementing it supersedes the fixed stereotype of
>   [[0012-functional-requirement-stereotypes|ADR-0012]] and changes the
>   functional-requirement template — a schema change, delivered by PR.
> - The inbox source `raw/backlog-requirements.md` (2026-10-10) elaborates the
>   same requirement (Cockburn levels, building blocks as cross-reference,
>   per-level sub-indexes); its capture refines this page.
> - The same meeting floated "no IDs for requirements, tree structure instead".
>   That is an idea under discussion, not a decision — recorded on
>   [[ISS-017-id-allocation-across-parallel-branches|ISS-017]].
