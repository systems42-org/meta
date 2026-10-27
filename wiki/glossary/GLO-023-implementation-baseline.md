---
id: GLO-023
type: glossary-term
title: Implementation baseline
status: draft
created: 2026-10-27
updated: 2026-10-27
sources: ["[[SRC-013-implement-loop-definition]]"]
related: ["[[GLO-021-implement-loop]]", "[[GLO-022-delivery-status]]", "[[FR-031-track-requirement-delivery]]", "[[FR-032-detect-requirement-drift]]"]
tags: [glossary]
aliases: [baseline]
bounded-context: Systems42 requirements workflow
agreed: false
stereotype:
---

# Implementation baseline

**Definition.** The Git commit that last changed a requirement page's delivery field or delivery-check timestamp, representing the page version used for the latest check.

**In context.** The drift check compares the current requirement page with the implementation baseline, ignoring the delivery fields themselves. Git history provides the commit reference; the requirement page stores the verification timestamp.

**Distinguish from.** A goal baseline is the measured starting value of a goal metric, not a Git revision ([[ISS-002-goal-baselines-missing]]).
