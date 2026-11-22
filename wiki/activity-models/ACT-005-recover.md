---
id: ACT-005
type: activity-model
title: Recover a specification from existing code
status: draft
created: 2026-11-21
updated: 2026-11-21
sources: ["[[SRC-037-recover-loop-definition]]"]
related: ["[[DT-025-recover-loop]]", "[[DT-026-abstraction]]", "[[ACT-001-capture]]", "[[ACT-002-inspect]]", "[[ACT-004-implement]]", "[[FR-035-recover-requirements-and-architecture-from-existing-code]]", "[[CON-001-human-decides-agent-proposes]]", "[[FR-038-answer-recovery-gaps-in-a-closing-round]]", "[[FR-036-recover-a-scope-into-a-recovery-report]]"]
tags: [activity-model]
actors: ["[[STK-002-requirements-engineers]]", "[[STK-004-software-system-architects]]"]
trigger: A human wants existing code reflected in the specification
---

# Recover a specification from existing code

**Trigger.** A human wants existing code reflected in the specification.

**Flow.**
1. Human — names the scope (a repository or a path in one) and, optionally, one named feature or building block to recover one level deeper.
2. Agent — reads what the wiki already holds for the scope and pins the code revision.
3. Agent — works top-down to the depth limit and writes each finding as an [[DT-026-abstraction|abstraction]] with its evidence, by the rules of [[FR-036-recover-a-scope-into-a-recovery-report|FR-036]].
4. Agent — compares the findings with the wiki: covered, missing, or in conflict.
5. Agent — writes the report to the `raw/` inbox and asks the human the gaps one at a time, top-down: open questions where only the human knows the answer, options with a recommendation only where a choice is to be made ([[FR-038-answer-recovery-gaps-in-a-closing-round|FR-038]]).
6. Human — answers, defers or rejects each gap; the agent records the answers in the report.
7. Human — selects what goes on to [[ACT-001-capture|Capture]].

**Outcome.** A fixed-revision report in the `raw/` inbox, with abstractions, evidence, answered gaps and open gaps, ready for a grill-gated Capture.

**Exceptions.**
- The code suggests a goal, stakeholder or rationale → it becomes a question, never a finding.
- A finding restates code → lift it to the capability it serves, or cut it.
- A requirement exists but its delivery evidence is missing → report it; the delivery check belongs to [[ACT-004-implement|Implement]].
- The code contradicts a requirement → report the conflict for a human decision; never pick a side.
- The human leaves gaps unanswered → they stay open in the report, and Capture's closing round asks them again or files Issues.

**Related.** [[DT-025-recover-loop]], [[FR-035-recover-requirements-and-architecture-from-existing-code]].
