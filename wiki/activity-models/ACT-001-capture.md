---
id: ACT-001
type: activity-model
title: Capture raw input into the spec
status: draft
created: 2026-10-06
updated: 2026-10-06
sources: ["[[raw/sources/SRC-001-capture-loop-definition]]"]
related: ["[[GLO-001-capture]]", "[[ACT-002-inspect]]", "[[ISS-001-clarify-loop-is-referenced-but-undefined]]"]
tags: [activity-model]
actors: []           # "Human" and "AI" — no [[STK-...]] pages exist yet; see open question in the log
trigger: A human provides raw input and triggers the AI to fill the Systems42 spec
---

# Capture raw input into the spec

**Trigger.** A human provides raw input (text documents, graphics, slides, audio, …) and triggers the AI to fill the spec.

**Flow.**
1. AI — transforms the input into clean, uniform markdown so further AI processing is easier.
2. AI — decides whether the input can be assigned to one or more spec chapters.
3. AI (fits) — puts the input into the respective sections and cross-links it.
4. AI (does not fit) — creates questions or Issues to be answered by a human (→ Clarify).

**Outcome.** The spec sections touched by the input are updated and cross-linked; every piece of input that could not be placed exists as a question or Issue for a human.

**Exceptions.**
- Input is already clean markdown → step 1 is a no-op.
- Input fits several chapters → filed in each, cross-linked between them (step 3).
- Input fits no chapter → no spec change, only questions/Issues (step 4).

**Related.** [[GLO-001-capture]], [[ACT-002-inspect]] (the loop that checks what Capture filed). The wiki's own instance of this loop is `_system/workflows/capture.md`. The input kinds are listed in the not-yet-captured source "Additional Requirements" (`raw/` inbox).

> [!assumption]
> The actors are a generic "Human" and "the AI"; the source does not say which stakeholder roles may trigger a capture.
