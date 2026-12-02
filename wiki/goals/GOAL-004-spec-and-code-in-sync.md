---
id: GOAL-004
type: goal
title: Specification and code in sync
status: draft
created: 2026-10-07
updated: 2026-12-02
sources: ["[[SRC-002-visions-and-goals]]"]
related: ["[[DT-001-living-spec]]", "[[GOAL-003-current-spec-at-near-zero-maintenance]]", "[[GOAL-006-predictable-change-effort]]", "[[ISS-002-goal-baselines-missing]]"]
tags: [goal]
stereotype: objective
parent: ["[[GOAL-001-systems42-vision]]"]
beneficiary: ["[[STK-005-development-teams]]"]
metric: Spec-first ratio — share of product changes that land in the spec before or together with the code
baseline: "23 %"
target: "80 %"
horizon: "2027-06"
short_title: Spec and code in sync
tile_claim:
---

# Specification and code in sync

## Objective

> follows [[PAM]]

- **Purpose.** The implementation follows the specification (spec-driven
  development), so the code does not drift away from it.
- **Advantage.** Development teams working in tandem with the analyst side avoid
  constant re-engineering of intent from source code.
- **Metric.** Spec-first ratio — share of product changes that land in the spec
  before or together with the code.

> [!note] Baseline measured
> 68 of 294 code commits in systems42-dashboard name an FR (23 %). Every one of them came after or with its FR, in meta (12 of 12) and in the dashboard (43 of 43). Git history on 2026-12-02 ([[ISS-002-goal-baselines-missing|ISS-002]]).

**Parent.** [[GOAL-001-systems42-vision|GOAL-001]].

## Impact

- **Addressed stakeholders:** see `beneficiary:`.
- **Served by:** projected from the **FR backlinks** ([[DR-018-projections-from-typed-edges|DR-018]]) — none yet.

> [!assumption] Two unverified assumptions carry this objective:
> 1. Spec–code sync is only achievable when implementation runs in tandem with
>    the specification work.
> 2. A high spec-first ratio actually reduces re-engineering effort. The metric
>    deliberately measures the behaviour, not this hypothesised benefit.

> [!note] Open points
> - No baseline, target or horizon yet — [[ISS-002-goal-baselines-missing|ISS-002]].
> - The code-bound half of the source's "Purpose 2" / "Advantage 2".
