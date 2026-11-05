---
title: Derive requirements from existing implementations
author: Peter Gerstbach
date: 2026-10-31
origin: Discussion with Claude and ChatGPT after the Implement stabilization review
---

# Derive requirements from existing implementations

Idea only; not ready for Capture. Working name: reverse engineering or
inventory. The purpose is to understand an existing system, not rebuild it.

## Purpose

Code could complement interviews, documentation and tickets when adopting
Systems42 for an existing product. It may also reveal unspecified behavior in
Systems42 itself; the extent of that gap has not been measured.

## Three cases

| Starting point | Handling |
|---|---|
| Requirement and implementation exist; evidence is missing | Verify through Implement and backfill delivery |
| Implementation exists; requirement is missing | Investigate behavior and propose requirements |
| Implementation conflicts with documented intent | Report the deviation for a human decision |

## First trial

1. Select one bounded function with potentially undocumented behavior.
2. Read its code, tests, documentation and related requirements.
3. Record findings against a fixed commit and specific file paths. Distinguish
   behavior observed in executed checks from conclusions inferred by reading.
4. Classify the behavior as covered, missing or conflicting with requirements.
5. Have the human confirm which proposed criteria express intended behavior;
   preserve uncertainty and rejected interpretations explicitly.
6. Save the findings as an immutable report in `raw/`, then use Capture and
   grilling for the selected, reviewed material. Verify delivery separately.

Limit the first trial to functional requirements. Architecture extraction is
later work; it must also distinguish observed structure from intended design.

## Rules

- Existing behavior may be a bug, compromise or obsolete feature. Derivation
  alone neither makes it a requirement nor proves delivery.
- Do not invent goals, stakeholder needs or rationale. Obtain supporting
  sources or human input; label remaining assumptions explicitly.
- Avoid circular evidence. Criteria and tests derived from the same code can
  repeat the same misunderstanding. Establish intended behavior through human
  confirmation or independent documentation, then verify it with suitable
  checks. An existing test is not automatically independent evidence.
- Start with a fixed-revision report as the source. An existing Source record
  can reference that report and its hash; a new code-provenance schema is not
  necessarily needed for the trial.

## Timing

Default: finish Implement stabilization (Phase 1), then try this manually with
existing tools. Introduce a skill only if repeatable work justifies it. A real
existing-code project may justify reprioritizing the trial; Phases 2 and 3 are
not prerequisites.

Before designing the trial, review the historical `retro` and `code-first`
proposals in `drafts/implement-merged.md` on `implement-drafts`. They are design
background, not assumed capabilities of the current loop.
