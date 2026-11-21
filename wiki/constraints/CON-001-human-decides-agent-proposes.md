---
id: CON-001
type: constraint
title: Human decides, agent proposes
status: draft
created: 2026-10-07
updated: 2026-10-07
sources: ["[[SRC-002-visions-and-goals]]"]
related: ["[[GOAL-001-systems42-vision]]", "[[ACT-005-recover]]", "[[FR-038-answer-recovery-gaps-in-a-closing-round]]", "[[FR-035-recover-requirements-and-architecture-from-existing-code]]"]
tags: [constraint]
category: organizational
---

# Human decides, agent proposes

**Constraint.** No requirement content is accepted, changed in meaning, or
resolved without an explicit human decision. The agent may draft,
cross-reference and flag; resolving contradictions, setting priorities and
moving a page to `accepted` require a human.

**Rationale / origin.** The source states twice that human judgment stays
"das Maß aller Dinge" (the measure of all things) —
[[SRC-002-visions-and-goals|SRC-002]]. Captured as a constraint rather than a
goal: it limits the solution, it is not an outcome with a metric.

**Impact.** Testable: every `accepted` status and every resolved Issue must
trace back to a human decision. Rules out fully autonomous agent workflows that
change requirement meaning; the agent's bookkeeping (summarising, linking,
flagging) stays allowed. Bounds [[GOAL-001-systems42-vision|GOAL-001]].
