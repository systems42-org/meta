---
id: FR-033
type: functional-requirement
title: Warn on changes to delivered requirements
status: draft
created: 2026-10-27
updated: 2026-10-27
sources: ["[[SRC-013-implement-loop-definition]]"]
related: ["[[FR-029-implement-requirements]]", "[[FR-031-track-requirement-delivery]]", "[[GLO-003-capture]]", "[[GLO-020-clarify]]", "[[ACT-001-capture]]", "[[ACT-003-clarify]]", "[[CON-001-human-decides-agent-proposes]]"]
tags: [functional-requirement]
notation: agile
level: story
parent: ["[[FR-029-implement-requirements]]"]
priority: Should
release: backlog
lane: backbone
order:
goal: ["[[GOAL-004-spec-and-code-in-sync]]", "[[GOAL-003-current-spec-at-near-zero-maintenance]]"]
---

# Warn on changes to delivered requirements

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-002-requirements-engineers|requirements engineer]] I want **Capture and Clarify to tell me when they edit a requirement with delivery `implemented` or `partial`**, so that **I know the implementation needs a fresh check**.

**Acceptance criteria.** > follows [[acceptance-criteria]]
- Given Capture edits a functional requirement with delivery `implemented` or `partial`, when it writes the updated page, then it tells the human that the requirement becomes `outdated` and needs an implementation check.
- Given Clarify edits a functional requirement with delivery `implemented` or `partial`, when it writes the updated page, then it tells the human that the requirement becomes `outdated` and needs an implementation check.
- Given a requirement has no delivery record, when Capture or Clarify edits it, then no implementation warning is shown.

**Hierarchy**

- **Parent:** [[FR-029-implement-requirements|FR-029]].
