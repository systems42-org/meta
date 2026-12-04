---
id: FR-016
type: functional-requirement
title: Inspect the spec against its rules
status: draft
created: 2026-10-13
updated: 2026-12-04
sources: ["[[SRC-007-team-meeting-2026-10-12]]", "[[SRC-006-inspect-loop-definition]]", "[[SRC-013-implement-loop-definition]]"]
related: ["[[DT-004-inspect]]", "[[ACT-002-inspect]]", "[[ISS-009-inspect-vocabulary-collides-with-constraint-type]]", "[[STK-002-requirements-engineers]]", "[[FR-029-implement-requirements]]", "[[FR-032-detect-requirement-drift]]"]
tags: [functional-requirement]
aliases: [Spec inspection]
stereotype: agile
level: feature
parent: []
priority: Should
release: backlog
lane: backbone
order:
goal: ["[[GOAL-002-reliable-specifications-faster]]", "[[GOAL-003-current-spec-at-near-zero-maintenance]]"]
---

# Inspect the spec against its rules

## Story

As a [[STK-002-requirements-engineers|requirements engineer]] I want **the AI to
check the spec against its rules and to add every finding to the list of
Issues**, so that **contradictions and gaps surface without me hunting for
them**.

**PROBLEM / GOAL**

Contradictions and gaps in a spec surface only when someone hunts for them.
In the [[DT-004-inspect|Inspect]] loop ([[ACT-002-inspect]]) the AI checks the
content of the spec against predefined [[DT-028-rule|rules]] and adds every
finding to the list of Issues for a human to [[DT-020-resolve|resolve]].
Inspect runs after a capture, at fixed intervals, or when a human asks for it.
It adds no requirements knowledge. It only judges what
[[DT-003-capture|Capture]] has filed.

**Success metric(s).** Share of Inspect findings produced by explicit rules
rather than ad-hoc LLM judgement.

**Scope.** in: checking the content of the spec against the rules; adding
every finding to the list of Issues; running after a capture, at fixed
intervals and on a human's request; explicit consistency rules
([[FR-017-define-consistency-rules-as-checkable-guardrails|FR-017]]);
suggestions of related requirements
([[FR-018-suggest-related-requirements|FR-018]]); the delivery drift check
([[FR-032-detect-requirement-drift|FR-032]]). · out: auto-fixing judgemental
findings (they stay Issues for the human,
[[CON-001-human-decides-agent-proposes|CON-001]]); adding requirements
knowledge ([[DT-003-capture|Capture]]); deciding Issues
([[DT-020-resolve|Resolve]]).

## Hierarchy

- **Parent:** none.
- **Children:** [[FR-017-define-consistency-rules-as-checkable-guardrails|FR-017]],
  [[FR-018-suggest-related-requirements|FR-018]].
