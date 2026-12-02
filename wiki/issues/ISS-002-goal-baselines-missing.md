---
id: ISS-002
type: issue
title: Objectives lack baselines, targets and horizons
status: resolved
created: 2026-10-07
updated: 2026-12-02
sources: ["[[SRC-002-visions-and-goals]]"]
related: ["[[GOAL-002-reliable-specifications-faster]]", "[[GOAL-003-current-spec-at-near-zero-maintenance]]", "[[GOAL-004-spec-and-code-in-sync]]", "[[GOAL-006-predictable-change-effort]]", "[[GOAL-007-faster-product-delivery-with-ai]]"]
tags: [issue]
severity: minor
kind: gap
raised-by: agent
resolved: 2026-12-02
---

# Objectives lack baselines, targets and horizons

**What's unresolved.** Five objectives have a [[PAM]] metric but no `baseline:`,
`target:` or `horizon:`, so none can be promoted to [[SMART]] yet.

**Affects.** [[GOAL-002-reliable-specifications-faster|GOAL-002]],
[[GOAL-003-current-spec-at-near-zero-maintenance|GOAL-003]],
[[GOAL-004-spec-and-code-in-sync|GOAL-004]],
[[GOAL-006-predictable-change-effort|GOAL-006]],
[[GOAL-007-faster-product-delivery-with-ai|GOAL-007]].
([[GOAL-005-fast-adoption|GOAL-005]] has a target but no baseline or horizon.)

**Context / evidence.** [[SRC-002-visions-and-goals|SRC-002]] leaves "Metric 1"
and "Metric 2" empty; the metrics were chosen in the capture discussion
(2026-10-07). The human chose one Issue for all baselines rather than per-goal
notes.

**Options.**
1. Measure baselines in a first pilot project, then set targets — evidence-based, slower.
2. Estimate baselines from the authors' practice experience now, revise after the pilot — fast, less reliable.

**Resolution.** Decided by the human on 2026-12-02, a third option: measure what the
Git history of meta and systems42-dashboard shows, estimate the rest, and
revise the estimates after the first pilot.

- Measured: GOAL-004 spec-first ratio 23 % (68 of 294 dashboard code commits
  name an FR, every one after or with its FR), GOAL-007 lead time median 0.9
  days (5 FRs in meta, from 0 to 44 days), and for GOAL-003 a rework proxy of
  1.5 follow-up commits per capture.
- Estimated, marked `[!assumption]` on each goal: the baselines of GOAL-002,
  GOAL-003 (effort), GOAL-005 and GOAL-006.
- Targets and horizons: GOAL-002 1 week by 2027-12, GOAL-003 ≤ 15 min by
  2027-06, GOAL-004 80 % by 2027-06, GOAL-005 ≤ 5 min by 2027-03, GOAL-006
  ±20 % by 2027-12, GOAL-007 ≤ 2 days by 2027-06.
