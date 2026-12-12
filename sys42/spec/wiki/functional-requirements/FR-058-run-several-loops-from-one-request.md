---
id: FR-058
type: functional-requirement
title: Run several loops from one request
status: draft
created: 2026-12-12
updated: 2026-12-12
sources: ["[[SRC-052-chained-runs-and-sources-from-outside-the-inbox]]"]
related: ["[[CON-001-human-decides-agent-proposes]]", "[[FR-029-implement-requirements]]", "[[FR-043-capture-a-source]]", "[[FR-049-keep-each-loop-s-procedure-in-one-skill]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: []
building-blocks: ["[[BB-006-loop-skills]]"]
priority: Should
lane: backbone
order:
goal: ["[[GOAL-002-reliable-specifications-faster]]"]
delivery:
delivery-checked:
---

# Run several loops from one request

## Story

As a [[STK-002-requirements-engineers|requirements engineer]] I want **to ask for several loops in one request**, so that **the work goes through without my starting each loop, and nothing passes without my decision**.

**Acceptance criteria.** > follows [[acceptance-criteria]]

- **Given** a request such as "capture, implement and open a PR", **then** the loops run one after the other in the order the work needs: Capture up to its commit, then Implement up to its pull request.
- Every loop keeps all its gates. The request itself approves none of them.
- An approval answers only the question it was given to. The plan of a later loop is presented once the earlier loop has produced what it needs, such as a story and its acceptance criteria.
- At each gate the agent names the loop and the gate.
- **Given** the human asks for a short run, **then** the questions are fewer and only those that matter. No gate is removed: an opening round may be a single question, never none.
- **Given** a closing round with no question, **then** the agent says so.
- The source record lists only questions that were asked and answers the human gave.

A loop has no short version of its own.

## Hierarchy

- **Parent:** none.
- **Children:** none.

> [!note] Open points
> None.
