---
id: FR-016
type: functional-requirement
title: Spec inspection
status: draft
created: 2026-10-13
updated: 2026-12-08
sources: ["[[SRC-007-team-meeting-2026-10-12]]"]
related: ["[[DT-004-inspect]]", "[[ACT-002-inspect]]", "[[ISS-009-inspect-vocabulary-collides-with-constraint-type]]", "[[STK-002-requirements-engineers]]", "[[FR-029-implement-requirements]]", "[[FR-032-detect-requirement-drift]]"]
tags: [functional-requirement]
stereotype: agile
level: feature
parent: []
priority: Should
lane: backbone
order:
goal: ["[[GOAL-002-reliable-specifications-faster]]", "[[GOAL-003-current-spec-at-near-zero-maintenance]]"]
---

# Spec inspection

## Story

As a [[STK-002-requirements-engineers|requirements engineer]] I want **the AI to
check the spec for consistency and point out what belongs together**, so that
**contradictions and gaps surface without me hunting for them**.

**PROBLEM / GOAL**

The [[DT-004-inspect|Inspect]] loop ([[ACT-002-inspect]]) runs today from
prose instructions: the twelve Checks in the `sys42-inspect` skill
([[BB-006-loop-skills]]), which that skill calls "this wiki's guardrails". There is no explicit, checkable rule
set, and no help in finding related requirements.

**Success metric(s).** Share of Inspect findings produced by explicit rules
rather than ad-hoc LLM judgement.

**Scope.** in: explicit consistency rules; LLM suggestions of related
requirements. · out: auto-fixing judgemental findings (they stay Issues for the
human, [[CON-001-human-decides-agent-proposes|CON-001]]).

## Hierarchy

- **Parent:** none.
- **Children:** [[FR-017-define-consistency-rules-as-checkable-guardrails|FR-017]],
  [[FR-018-suggest-related-requirements|FR-018]].

> [!note] Open points
> - The loop itself is core and partly running, hence Should; both children
>   are Could (meeting: "Mittel"; human, 2026-10-13).
