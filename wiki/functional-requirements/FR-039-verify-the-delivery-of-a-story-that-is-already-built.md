---
id: FR-039
type: functional-requirement
title: Verify the delivery of a story that is already built
status: draft
created: 2026-11-25
updated: 2026-11-25
sources: ["[[SRC-039-verify-delivery-of-already-built-stories]]"]
related: ["[[FR-029-implement-requirements]]", "[[FR-031-track-requirement-delivery]]", "[[FR-036-recover-a-scope-into-a-recovery-report]]", "[[DT-021-implement-loop]]", "[[DT-022-delivery-status]]", "[[ACT-004-implement]]", "[[ACT-005-recover]]", "[[ACT-001-capture]]", "[[CON-001-human-decides-agent-proposes]]", "[[STK-002-requirements-engineers]]"]
tags: [functional-requirement]
notation: agile
level: story
parent: ["[[FR-029-implement-requirements]]"]
building-blocks: []
priority: Should
release: backlog
lane: backbone
order:
goal: ["[[GOAL-004-spec-and-code-in-sync]]"]
---

# Verify the delivery of a story that is already built

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-002-requirements-engineers|requirements engineer]] I want **a verify run that checks stories already built against their acceptance criteria and records their delivery, without a plan, a branch or a build**, so that **built stories show a checked delivery state instead of none, and no state claims a check that never ran**.

**Acceptance criteria.** > follows [[acceptance-criteria]]

- **Given** stories with acceptance criteria, **when** a verify run starts, **then** the human selects the stories, one or several; the agent never selects them.
- **Given** a story with `delivery: outdated` whose code has not changed, **when** the human selects it, **then** the verify run is its human-confirmed recheck ([[FR-031-track-requirement-delivery|FR-031]]), and the commit sets the new baseline.
- **Given** a selected feature without stories, **when** the run starts, **then** the agent reports it and writes no stories; stories are written through [[DT-003-capture|Capture]] or [[DT-020-clarify|Clarify]] first.
- **Given** a verify run, **when** it runs, **then** there is no plan to approve, no build branch and no change to any deliverable.
- **Given** a selected story, **when** the agent checks it, **then** every acceptance criterion is recorded as `pass`, `fail` or `not verified`, each with evidence. A test, a command or a code review counts; a code review names the place in the code that meets this criterion, and an impression of the whole feature is not evidence.
- **Given** all criteria of a story pass, **when** the human confirms the result table in the conversation, **then** the agent sets `delivery: implemented` and `delivery-checked`, and commits to `main` with the result table in the commit message; the log entry names that commit.
- **Given** a criterion fails, **when** the run ends, **then** the story gets no delivery fields, and the agent asks the human whether the code or the criterion is wrong; only an unanswered question becomes an Issue.
- **Given** no criterion fails but some are `not verified`, for example because they are hard to measure, **when** the human explicitly accepts the story, **then** it gets `delivery: implemented`, and the commit message names the criteria that were not verified. Without that acceptance, it gets no delivery fields.
- **Given** Capture of a recovery report ([[FR-036-recover-a-scope-into-a-recovery-report|FR-036]]) has finished, **when** the report lists delivery candidates that have stories, **then** Capture names them and offers a verify run; it does not start one.

## Hierarchy

- **Parent:** [[FR-029-implement-requirements|FR-029]].

> [!note] Open points
> - Not built yet. The workflow changes go in one PR: the verify run and the acceptance of `not verified` criteria in `_system/workflows/implement.md` and the `implement` skill, the offer at the end of `_system/workflows/capture.md`, and "backfill run" renamed to "verify run" in `_system/workflows/recover.md`.
