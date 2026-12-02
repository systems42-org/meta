---
id: FR-002
type: functional-requirement
title: Multi-format source capture
status: draft
created: 2026-10-07
updated: 2026-10-13
sources: ["[[SRC-004-additional-requirements]]", "[[SRC-007-team-meeting-2026-10-12]]"]
related: ["[[STK-001-business-analysts]]", "[[STK-002-requirements-engineers]]", "[[DT-002-starter-kit]]", "[[FR-014-capture-a-meeting-transcript]]", "[[FR-015-prepare-and-redact-a-meeting-source-before-it-enters-raw]]"]
tags: [functional-requirement]
stereotype: agile
level: feature
parent: []
priority: Must
release: backlog
lane: backbone
order:
goal: ["[[GOAL-002-reliable-specifications-faster]]", "[[GOAL-003-current-spec-at-near-zero-maintenance]]"]
---

# Multi-format source capture

## Story

As a [[STK-001-business-analysts|business analyst]] I want **to capture sources
in the formats they actually arrive in**, so that **no requirement knowledge is
lost to a format barrier**.

**Formats and priority** (> follows [[MoSCoW]]; human-confirmed 2026-10-07):
- **Text documents** (Markdown, Word, PDF) — **Must**
- **Graphics** (diagrams, whiteboard photos) — **Should**
- **PowerPoint slides** — **Should**
- **Audio** (e.g. interview recordings) — **Could**; needs transcription first,
  a capability of its own.

The feature's overall priority is Must because text capture is; to be split into
one story per format as the backlog grows.

## Hierarchy

No parent epic yet.

- **Children:** [[FR-014-capture-a-meeting-transcript|FR-014]].
- **Related:** [[FR-015-prepare-and-redact-a-meeting-source-before-it-enters-raw|FR-015]]
  (an idea, Won't: a helper that redacts a meeting source before it enters `raw/`).

> [!note] Open points
> - Source lists inputs as "various kinds of text documents, graphics,
>   PowerPoint slides, audio files, …" ([[SRC-004-additional-requirements|SRC-004]]);
>   the human classified them as requirements on the capture capability, not scope.
> - "Capture" is the new name for "ingest" (renaming branch in progress).
