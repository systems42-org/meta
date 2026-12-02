---
id: FR-018
type: functional-requirement
title: Suggest related requirements
status: draft
created: 2026-10-13
updated: 2026-10-13
sources: ["[[SRC-007-team-meeting-2026-10-12]]"]
related: ["[[DT-004-inspect]]", "[[CON-001-human-decides-agent-proposes]]", "[[STK-002-requirements-engineers]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-016-spec-inspection]]"]
priority: Could
release: backlog
lane: backbone
order:
goal: ["[[GOAL-002-reliable-specifications-faster]]"]
---

# Suggest related requirements

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-002-requirements-engineers|requirements engineer]] I want **the AI to
suggest requirements that might belong together**, so that **I spot duplicates
and missing links I would otherwise overlook**.

**Acceptance criteria.** > follows [[acceptance-criteria]]
- Given two requirements with overlapping meaning but no link, when Inspect
  runs, then it suggests linking or merging them, with a reason.
- Given a suggestion, then nothing changes until the human accepts it
  ([[CON-001-human-decides-agent-proposes|CON-001]]).

## Hierarchy

- **Parent:** [[FR-016-spec-inspection|FR-016]].
