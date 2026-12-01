---
id: ACT-004
type: activity-model
title: Implement a functional requirement
status: draft
created: 2026-10-27
updated: 2026-12-01
sources: ["[[SRC-013-implement-loop-definition]]", "[[SRC-039-verify-delivery-of-already-built-stories]]"]
related: ["[[DT-021-implement-loop]]", "[[DT-022-delivery-status]]", "[[DT-023-implementation-baseline]]", "[[DT-024-use-case-slice]]", "[[ACT-001-capture]]", "[[ACT-002-inspect]]", "[[ACT-003-resolve]]", "[[FR-029-implement-requirements]]", "[[CON-001-human-decides-agent-proposes]]", "[[ACT-005-recover]]", "[[FR-039-verify-the-delivery-of-a-story-that-is-already-built]]"]
tags: [activity-model]
actors: ["[[STK-002-requirements-engineers]]", "[[STK-005-development-teams]]"]
trigger: A human wants one or more functional requirements or a use-case slice implemented
---

# Implement a functional requirement

**Trigger.** A human wants one or more functional requirements or a use-case slice implemented.

**Flow.**
1. Human — selects the requirement or slice; by default one story or one use-case slice is selected per run.
2. Agent — checks that the selected criteria exist, lists open Issues and applicable quality requirements and constraints, and marks each as blocking or non-blocking for this slice.
3. Human — confirms the readiness assessment and approves or edits the proposed plan. No implementation starts before approval.
4. Agent — implements on a dedicated branch and records `Implements: <FR-ID>` on commits. It seeks renewed approval if the outcome, behaviour, dependencies or selected criteria change.
5. Agent — checks every selected acceptance criterion and records pass, fail or not verified with evidence. A passing test suite alone does not establish coverage of every selected criterion.
6. Agent — updates delivery status and timestamp, appends an Implement entry to the log, and prepares one PR containing the approved plan and criterion-by-criterion evidence.
7. Agent — updates the branch from `main`, reruns the drift check and rechecks affected criteria if a requirement changed.
8. Human — reviews and merges the PR.

**Outcome.** A human-reviewed PR records the approved plan, checked evidence and delivery state for the selected requirements.

**Exceptions.**
- A blocking question → route it to [[ACT-003-resolve|Resolve]]; do not implement around it.
- An open question affects an unselected extension but not this slice → record it as non-blocking for the selected slice.
- The run crashes before merge → no delivery state reaches `main`; the branch can be resumed or deleted.
- Only part of a use case is completed → record `partial` and identify the slice in commit trailers.
- The selected stories are already built → a verify run: steps 3, 4 and 7 are skipped, the human confirms the result table instead of a PR, and the agent commits to `main` ([[FR-039-verify-the-delivery-of-a-story-that-is-already-built|FR-039]]).

**Related.** [[DT-021-implement-loop]], [[DT-022-delivery-status]], [[FR-029-implement-requirements]].
