---
id: FR-025
type: functional-requirement
title: Write requirements as EARS sentences
status: draft
created: 2026-10-15
updated: 2026-10-27
sources: ["[[SRC-009-additional-requirement-types]]", "[[SRC-012-functional-requirement-level-and-notation]]"]
related: ["[[GLO-016-ears-requirement]]", "[[GLO-013-requirement-notation]]", "[[FR-026-write-requirements-in-prose-with-acceptance-criteria]]", "[[ISS-003-standard-definition-for-review-ready-spec]]", "[[STK-002-requirements-engineers]]"]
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

# Write requirements as EARS sentences

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-002-requirements-engineers|requirements engineer]] I want **to choose
the EARS notation, so that captured requirements are written as single
[[GLO-016-ears-requirement|EARS]] sentences**, so that **trigger, state and
response of each rule are explicit and testable, without the noise of
"As a … I want …"**.

**Acceptance criteria.** > follows [[acceptance-criteria]]
- Given a project or building block on the EARS notation, when a source states a
  single function or rule, then capture writes it as one sentence in one of the
  five EARS patterns.
- Given an EARS requirement, then its obligation (*shall / should / may*) is in
  the sentence and its priority ([[MoSCoW]]) is in a separate field.
- Given an EARS requirement, then it carries a stable ID, a rationale and links
  to related items ([[FR-023-requirements-schemas|FR-023]]).

## Hierarchy

- **Parent:** [[FR-023-requirements-schemas|FR-023]].

> [!note] Open points
> - EARS is lightweight and widely used, and the source says it fits ISO/IEC/IEEE
>   29148 ([[SRC-009-additional-requirement-types|SRC-009]]).
> - Priority Should. Hierarchy Feature → Requirement by default (human,
>   2026-10-15).
