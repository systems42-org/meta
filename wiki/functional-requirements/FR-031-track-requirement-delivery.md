---
id: FR-031
type: functional-requirement
title: Track requirement delivery
status: draft
created: 2026-10-27
updated: 2026-11-25
sources: ["[[SRC-013-implement-loop-definition]]", "[[SRC-039-verify-delivery-of-already-built-stories]]"]
related: ["[[FR-029-implement-requirements]]", "[[DT-022-delivery-status]]", "[[DT-023-implementation-baseline]]", "[[DT-024-use-case-slice]]", "[[DR-038-functional-requirement-notations-and-levels]]", "[[STK-002-requirements-engineers]]", "[[FR-039-verify-the-delivery-of-a-story-that-is-already-built]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-029-implement-requirements]]"]
priority: Should
release: backlog
lane: backbone
order:
goal: ["[[GOAL-004-spec-and-code-in-sync]]"]
---

# Track requirement delivery

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-002-requirements-engineers|requirements engineer]] I want **each directly implementable functional requirement to record its delivery state and last check time**, so that **I can tell whether its current specification has verified implementation**.

**Acceptance criteria.** > follows [[acceptance-criteria]]
- Given a directly implementable FR has not been checked by the loop, when I inspect its page, then no delivery value is inferred and absence means no record, not “not implemented”.
- Given an Implement run completes, when its PR is prepared, or a verify run is committed ([[FR-039-verify-the-delivery-of-a-story-that-is-already-built|FR-039]]), then the requirement records `delivery` and `delivery-checked` as a timestamp.
- Given Git records a checked state of `implemented` or `partial`, when it changes either delivery field, then that commit is the implementation baseline; no baseline hash is copied into the requirement page.
- Given a delivery check finds drift, when the page becomes `outdated`, then the previous active baseline remains in effect until a human confirms a successful recheck and a new active-state commit is recorded.
- Given a merge strategy may discard individual commit trailers, when the Implement PR is titled, then the PR title names the requirement so delivery remains traceable.
- Given some but not all slices of a use-case requirement are implemented, when a run is checked, then its delivery is `partial` and the implemented slice is identified in commit trailers.
- Given Agile features or stories refine a use case ([[DR-038-functional-requirement-notations-and-levels|DR-038]] amendment), when the use case is checked as `implemented`, then every refining story, including the stories of a refining feature, is `implemented` too; otherwise the use case is at most `partial`. The Implement run on the use case checks and records those stories as well (human, 2026-10-29).
- Given a story that refines a use case becomes `outdated`, when the delivery check runs, then it also reports the use case for a human recheck and leaves the use case's delivery unchanged (human, 2026-10-29).
- Given all acceptance criteria for a directly implementable story pass, when the implementation is checked, then its delivery is `implemented`; a story with incomplete criteria is not marked `partial`.
- Given no criterion of a story fails but some are `not verified`, when the human explicitly accepts the story, then its delivery is `implemented` and the commit or PR names the criteria that were not verified (human, 2026-11-25).
- Given the implementing PR is reverted, when the revert is merged, then the delivery fields revert with it.
- Given a requirement is deprecated while code remains, when the removal work has not completed, then the delivery remains `implemented` or `outdated`; it becomes `removed` only after the implementation is removed.
- Given a feature or epic has children with delivery values, when its progress is displayed, then its delivery is derived from its children rather than stored as another direct status.
- Given a quality requirement or constraint is not a functional requirement, when its page is inspected, then it has no direct delivery field.

**Hierarchy**

- **Parent:** [[FR-029-implement-requirements|FR-029]].

> [!note] Open points
> The `delivery` field is separate from the page maturity `status`; only directly implementable levels of the unified FR type may carry it ([[DR-038-functional-requirement-notations-and-levels]]). An `outdated` transition preserves the last active baseline; only a human-confirmed successful recheck establishes a new one.
