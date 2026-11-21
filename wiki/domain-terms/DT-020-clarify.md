---
id: DT-020
type: domain-term
title: Clarify
status: draft
created: 2026-10-16
updated: 2026-10-16
sources:
- '[[SRC-010-clarify-loop-definition]]'
related:
- '[[ACT-003-clarify]]'
- '[[DT-003-capture]]'
- '[[DT-004-inspect]]'
- '[[FR-028-clarify-open-issues-with-the-ai]]'
- '[[ISS-008-clarify-loop-is-referenced-but-undefined]]'
- '[[DT-025-recover-loop]]'
tags:
- domain-term
aliases:
- clarify loop
- clarification
- GLO-020
- GLO-020-clarify
bounded-context: Systems42 method
agreed: false
stereotype: null
---

# Clarify

**Definition.** The loop in which humans improve the existing Systems42 spec by picking an open Issue, discussing it with the AI, and having the spec — or its rules, guardrails and constraints — updated with what the discussion settled.

**In context.** Clarify is the third Systems42 loop and the one that drains what the other two produce: [[DT-003-capture|Capture]] leaves questions and Issues for input it cannot place, and [[DT-004-inspect|Inspect]] adds a finding per breach of a rule. The AI presents the spec and the list of Issues as a dashboard; the human chooses any Issue; the AI updates the spec on request. Unlike the other two loops it is always started by a human. The flow is modelled in [[ACT-003-clarify]]. In this wiki the human-facing grilling round of Capture (step 6) is the nearest running instance, but there is no dedicated `_system/workflows/clarify.md` yet.

**Distinguish from.** [[DT-003-capture|Capture]] — brings *new* raw input into the spec. [[DT-004-inspect|Inspect]] — only *finds* problems. Clarify neither imports nor detects: it *decides*, with a human. The **Issue list** is Clarify's input, not Clarify itself ([[ISS-008-clarify-loop-is-referenced-but-undefined|ISS-008]], option 3).

> [!note] Notes
> The source says Clarify may also change "the rules/guardrails/constraints". These are the rules Inspect checks against; see [[ISS-009-inspect-vocabulary-collides-with-constraint-type]] for why "constraints" is ambiguous with the Constraint content type.
