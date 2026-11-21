---
id: FR-038
type: functional-requirement
title: Answer recovery gaps in a closing round
status: draft
created: 2026-11-21
updated: 2026-11-21
sources: ["[[SRC-037-recover-loop-definition]]"]
related: ["[[FR-035-recover-requirements-and-architecture-from-existing-code]]", "[[FR-036-recover-a-scope-into-a-recovery-report]]", "[[ACT-005-recover]]", "[[ACT-001-capture]]", "[[CON-001-human-decides-agent-proposes]]", "[[STK-002-requirements-engineers]]"]
tags: [functional-requirement]
notation: agile
level: story
parent: ["[[FR-035-recover-requirements-and-architecture-from-existing-code]]"]
building-blocks: []
priority: Should
release: unscheduled
lane: backbone
order: 3
goal: ["[[GOAL-004-spec-and-code-in-sync]]", "[[GOAL-006-predictable-change-effort]]"]
delivery:
delivery-checked:
---

# Answer recovery gaps in a closing round

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-002-requirements-engineers|requirements engineer]] I want **the Recover run to end with the gaps as numbered questions, each with a recommended answer, and my answers recorded in the report**, so that **intent I confirmed with the code in front of me reaches Capture as part of a fixed source**.

**Acceptance criteria.** > follows [[acceptance-criteria]]

The round follows the closing round of [[ACT-001-capture|Capture]] (`_system/workflows/capture.md`, step 6). These criteria state only what differs:

- **Given** a finished run, **when** the agent asks the round, **then** the gaps are ordered top-down, from goals and context to features and building blocks.
- **Given** the human's answers, **when** the agent records them, **then** each answered gap shows the answer in the report, and each unanswered or deferred gap stays marked open.
- **Given** the report with its answers, **when** the human hands it to Capture, **then** the report is not edited again; open gaps are asked in Capture's closing round or become Issues.

## Hierarchy

- **Parent:** [[FR-035-recover-requirements-and-architecture-from-existing-code|FR-035]].
