---
id: FR-014
type: functional-requirement
title: Capture a meeting transcript
status: draft
created: 2026-10-13
updated: 2026-10-13
sources: ["[[SRC-007-team-meeting-2026-10-12]]"]
related: ["[[DT-003-capture]]", "[[ACT-001-capture]]", "[[STK-001-business-analysts]]", "[[FR-015-prepare-and-redact-a-meeting-source-before-it-enters-raw]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-002-multi-format-source-capture]]"]
priority: Should
release: backlog
lane: backbone
order:
goal: ["[[GOAL-003-current-spec-at-near-zero-maintenance]]"]
---

# Capture a meeting transcript

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-001-business-analysts|business analyst]] I want **to capture a meeting
transcript or meeting minutes**, so that **decisions, requirements and open
points from the meeting reach the spec without me rewriting them**.

**Acceptance criteria.** > follows [[acceptance-criteria]]
- Given a meeting transcript in the `raw/` inbox, when I capture it, then
  decisions, new requirements and open points are each filed as such.
- Given the meeting only floated an idea, then it is recorded as an idea (e.g.
  on an Issue), not as an agreed requirement.
- Given the minutes rate priorities in their own scale, then the human is asked
  how it maps to [[MoSCoW]] before pages are written.

## Hierarchy

- **Parent:** [[FR-002-multi-format-source-capture|FR-002]].

> [!note] Open points
> - This very capture (meeting of 2026-10-12) is the first instance; the
>   decided-vs-idea split came up for the ID question
>   ([[ISS-017-id-allocation-across-parallel-branches|ISS-017]]).
