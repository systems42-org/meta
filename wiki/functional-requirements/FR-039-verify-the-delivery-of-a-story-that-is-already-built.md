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
- **Given** a selected feature without stories, **when** the run starts, **then** the agent reports it and writes no stories; stories are written through [[DT-003-capture|Capture]] or [[DT-020-clarify|Clarify]] first.
- **Given** a verify run, **when** it runs, **then** there is no plan to approve, no build branch and no change to any deliverable.
- **Given** a selected story, **when** the agent checks it, **then** every acceptance criterion is recorded as `pass`, `fail` or `not verified`, each with evidence.
- **Given** all criteria of a story pass, **when** the human confirms the result table in the conversation, **then** the agent sets `delivery: implemented` and `delivery-checked`, and commits to `main` with the result table in the commit message; the log entry names that commit.
- **Given** a criterion fails or is not verified, **when** the run ends, **then** the story gets no delivery fields, and the agent asks the human whether the code or the criterion is wrong; only an unanswered question becomes an Issue.
- **Given** Capture of a recovery report ([[FR-036-recover-a-scope-into-a-recovery-report|FR-036]]) has finished, **when** the report lists delivery candidates that have stories, **then** Capture names them and offers a verify run; it does not start one.

## Hierarchy

- **Parent:** [[FR-029-implement-requirements|FR-029]].

> [!note] Open points
> - [[ACT-005-recover|Recover]]'s workflow calls this a "backfill run". Aligning it with "verify run" is a change to `_system/` and goes in its own PR.
