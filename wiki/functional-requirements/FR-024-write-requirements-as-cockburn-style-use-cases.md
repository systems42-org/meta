---
id: FR-024
type: functional-requirement
title: Write requirements as Cockburn-style use cases
status: draft
created: 2026-10-15
updated: 2026-10-27
sources: ["[[SRC-009-additional-requirement-types]]", "[[SRC-012-functional-requirement-level-and-notation]]"]
related: ["[[DT-013-requirement-notation]]", "[[DT-009-goal-level]]", "[[DT-010-scope-building-block]]", "[[ISS-019-use-cases-folder-redundant]]", "[[FR-004-choose-the-hierarchy-vocabulary-per-project]]", "[[STK-002-requirements-engineers]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-023-requirements-schemas]]"]
priority: Should
release: backlog
lane: backbone
order:
goal: ["[[GOAL-002-reliable-specifications-faster]]", "[[GOAL-007-faster-product-delivery-with-ai]]"]
delivery: implemented
delivery-checked: 2026-11-28T21:45:29+01:00
---

# Write requirements as Cockburn-style use cases

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-002-requirements-engineers|requirements engineer]] I want **to choose
the use-case notation, so that captured requirements are written as Cockburn-style
use cases**, so that **every step of a multi-step interaction is asked "what can
go wrong here?", and what must hold even on failure is stated**.

**Acceptance criteria.** > follows [[acceptance-criteria]]
- Given the use-case notation, when the source and recorded answers support a
  Kite, a Sea use case or both, then Capture drafts the supported cases. It
  links supported Sea cases to their Kite when both levels are supported.
- Given a supported use case, when Capture drafts the main flow, then it
  checks each step for successful alternatives and failures. For Sea cases
  it names who acts and shows observable system responses. It records each
  supported extension at the level that owns it.
- Given uncertainty about whether to create a use case or which level applies,
  then Capture asks during initial grilling before drafting that case. Given
  an unresolved behavior question about a supported draft, then Capture asks
  in the closing round, links confirmed answers and records remaining
  questions as Issues linked to the draft.
- Given a use case ready to verify, when acceptance tests are prepared, then
  the main flow, extensions and applicable guarantees provide the test paths
  and expected outcomes.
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
