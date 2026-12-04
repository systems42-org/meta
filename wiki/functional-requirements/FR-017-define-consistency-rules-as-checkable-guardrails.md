---
id: FR-017
type: functional-requirement
title: Define consistency rules
status: draft
created: 2026-10-13
updated: 2026-12-04
sources: ["[[SRC-007-team-meeting-2026-10-12]]", "[[SRC-042-requirements-for-types-and-templates]]"]
related: ["[[DT-004-inspect]]", "[[ISS-009-inspect-vocabulary-collides-with-constraint-type]]", "[[STK-002-requirements-engineers]]", "[[FR-041-check-the-metamodel-for-consistency]]"]
tags: [functional-requirement]
aliases: [Define consistency rules as checkable guardrails]
stereotype: agile
level: story
parent: ["[[FR-016-spec-inspection]]"]
priority: Could
release: backlog
lane: backbone
order:
goal: ["[[GOAL-002-reliable-specifications-faster]]"]
---

# Define consistency rules

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-002-requirements-engineers|requirements engineer]] I want **to define
consistency rules between spec elements explicitly, for Inspect to check**,
so that **the same check gives the same result every time and I can add
rules my project needs**.

**Acceptance criteria.** > follows [[acceptance-criteria]]
- Given a rule such as "every story has a parent feature", when Inspect runs,
  then every violation becomes a finding naming the rule.
- Given a page uses a field that its stereotype does not allow, such as a
  vision with a metric, when Inspect runs, then this becomes a finding naming
  the rule ([[SRC-042-requirements-for-types-and-templates|SRC-042]]).
- Given I add a project-specific rule, then the next Inspect run applies it.
- Given the checks that Inspect makes from prose instructions, then each is
  either expressed as such a rule or explicitly kept as an LLM judgement check.

## Hierarchy

- **Parent:** [[FR-016-spec-inspection|FR-016]].
