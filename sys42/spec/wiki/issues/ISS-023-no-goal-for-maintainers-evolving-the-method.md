---
id: ISS-023
type: issue
title: Which goal does evolving the method serve?
status: resolved
created: 2026-12-01
updated: 2026-12-02
sources: ["[[SRC-042-requirements-for-types-and-templates]]"]
related: ["[[FR-040-evolve-the-method]]", "[[STK-008-founders-and-maintainers]]", "[[GOAL-001-systems42-vision]]"]
tags: [issue]
severity: minor
kind: gap
category: requirements
raised-by: agent
owner: "[[STK-008-founders-and-maintainers]]"
resolved: 2026-12-02
---

# Which goal does evolving the method serve?

**What's unresolved.** [[FR-040-evolve-the-method|FR-040]] has no goal and no success metric. No goal covers the maintainers evolving the method.

**Affects.** [[FR-040-evolve-the-method|FR-040]] and its stories.

**Context / evidence.** [[STK-008-founders-and-maintainers|STK-008]] is deliberately not a goal beneficiary (human decision, 2026-10-07). In the closing round of [[SRC-042-requirements-for-types-and-templates|SRC-042]] the human saw that a goal for the maintainers is missing and left it open for now.

**Options.**
1. A new objective for the maintainers under [[GOAL-001-systems42-vision|GOAL-001]]. This revisits the 2026-10-07 decision.
2. FR-040 stays without a goal, as a maintainer epic outside the goal tree.

**Resolution.** Decided by the human on 2026-12-02, a third option:
[[FR-040-evolve-the-method|FR-040]] is an enabler (`lane: platform`). It needs
no goal of its own, as [rule-fr-traces-to-goal](https://github.com/systems42-org/systems42/blob/main/sys42/method/metamodel/rules/rule.fr-traces-to-goal.md)
allows for enablers. A method that improves without breaking its projects
serves [[GOAL-003-current-spec-at-near-zero-maintenance|GOAL-003]] and
[[GOAL-005-fast-adoption|GOAL-005]] indirectly.
[[STK-008-founders-and-maintainers|STK-008]] stays out of the goal tree
(decision of 2026-10-07).
