---
id: FR-024
type: functional-requirement
title: Write requirements as Cockburn-style use cases
status: draft
created: 2026-10-15
updated: 2026-10-27
sources: ["[[SRC-009-additional-requirement-types]]", "[[SRC-012-functional-requirement-level-and-notation]]"]
related: ["[[GLO-013-requirement-notation]]", "[[GLO-009-goal-level]]", "[[GLO-010-scope-building-block]]", "[[ISS-019-use-cases-folder-redundant]]", "[[FR-004-choose-the-hierarchy-vocabulary-per-project]]", "[[STK-002-requirements-engineers]]"]
tags: [functional-requirement]
notation: agile
level: story
parent: ["[[FR-023-requirements-schemas]]"]
priority: Should
release: backlog
lane: backbone
order:
goal: ["[[GOAL-002-reliable-specifications-faster]]", "[[GOAL-007-faster-product-delivery-with-ai]]"]
---

# Write requirements as Cockburn-style use cases

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-002-requirements-engineers|requirements engineer]] I want **to choose
the use-case notation, so that captured requirements are written as Cockburn-style
use cases**, so that **every step of a multi-step interaction is asked "what can
go wrong here?", and what must hold even on failure is stated**.

**Acceptance criteria.** > follows [[acceptance-criteria]]
- Given a project or building block on the use-case notation, when a source
  describes a multi-step interaction between an actor and the system, then
  capture writes it as a use case with a main flow, extensions per step, and a
  minimal guarantee.
- Given a main-flow step for which the source names no failure, then capture
  asks the human what can go wrong at that step before writing the use case.
- Given a use case whose minimal guarantee is missing, then Inspect flags it.
- Given a use case, then it carries a stable ID, a rationale and links to
  related items ([[FR-023-requirements-schemas|FR-023]]).

## Hierarchy

- **Parent:** [[FR-023-requirements-schemas|FR-023]].

> [!note] Open points
> - The extensions section asks "what can go wrong at each step?", which is
>   where most hidden requirements are found
>   ([[SRC-009-additional-requirement-types|SRC-009]]).
> - The current `summary | user-goal | subfunction` levels map to `kite | sea | fish`.
>   New use-case requirements use `FR-NNN` IDs and `notation: use-case`; the
>   question about Activity Models versus Activity Diagrams remains open on
>   [[ISS-019-use-cases-folder-redundant|ISS-019]].
