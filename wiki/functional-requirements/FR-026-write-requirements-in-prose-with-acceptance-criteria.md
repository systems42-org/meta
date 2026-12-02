---
id: FR-026
type: functional-requirement
title: Write requirements in prose with acceptance criteria
status: draft
created: 2026-10-15
updated: 2026-10-27
sources: ["[[SRC-009-additional-requirement-types]]", "[[SRC-012-functional-requirement-level-and-notation]]"]
related: ["[[DT-013-requirement-notation]]", "[[DT-016-ears-requirement]]", "[[FR-025-write-requirements-as-ears-sentences]]", "[[acceptance-criteria]]", "[[STK-002-requirements-engineers]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-023-requirements-schemas]]"]
priority: Could
release: backlog
lane: backbone
order:
goal: ["[[GOAL-002-reliable-specifications-faster]]", "[[GOAL-007-faster-product-delivery-with-ai]]"]
---

# Write requirements in prose with acceptance criteria

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-002-requirements-engineers|requirements engineer]] I want **to choose
the prose notation, so that captured requirements are written as prose with
acceptance criteria**, so that **rules with exceptions, and rules that need
context, are stated in full instead of being forced into one sentence**.

**Acceptance criteria.** > follows [[acceptance-criteria]]
- Given a project or building block on the prose notation, when a source states a
  rule with exceptions or one that needs context, then capture writes it as
  prose followed by acceptance criteria.
- Given a prose requirement, then its acceptance criteria are either a
  checklist or Given–When–Then scenarios with concrete example data.
- Given a prose requirement, then it carries a stable ID, a rationale and links
  to related items ([[FR-023-requirements-schemas|FR-023]]).

## Hierarchy

- **Parent:** [[FR-023-requirements-schemas|FR-023]].

> [!note] Open points
> - The source calls prose "the fallback" and prefers EARS where a requirement
>   fits it ([[SRC-009-additional-requirement-types|SRC-009]]). The human made
>   prose is a notation of its own, not a fallback inside the EARS notation
>   (2026-10-15).
> - Priority Could. Hierarchy Feature → Requirement by default (human,
>   2026-10-15).
