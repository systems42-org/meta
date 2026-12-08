---
id: DT-020
type: domain-term
title: Resolve
status: draft
created: 2026-10-16
updated: 2026-12-08
sources:
- '[[SRC-010-clarify-loop-definition]]'
related:
- '[[ACT-003-resolve]]'
- '[[DT-003-capture]]'
- '[[DT-004-inspect]]'
- '[[FR-028-resolve-open-issues-with-the-ai]]'
- '[[ISS-008-clarify-loop-is-referenced-but-undefined]]'
- '[[DT-025-recover-loop]]'
- '[[ISS-022-rename-the-clarify-loop-to-resolve]]'
tags:
- domain-term
aliases:
- Clarify
- clarify loop
- resolve loop
- clarification
- GLO-020
- GLO-020-clarify
- DT-020-clarify
bounded-context: Systems42 method
agreed: false
stereotype: null
---

# Resolve

**Definition.** The loop in which a human picks an open Issue, discusses it with the AI and decides it, and the AI applies the decision to the Systems42 spec or to its rules. The loop ends with the Issue `resolved`, with `in-progress` when the decision settles only a part of it, or with `wontfix` when the human decides that it will not be acted on, now or later. An Issue the human postpones keeps its status.

**In context.** Resolve is the third Systems42 loop and the one that drains what the other two produce: [[DT-003-capture|Capture]] leaves questions and Issues for input it cannot place, and [[DT-004-inspect|Inspect]] adds a finding per breach of a rule. The AI presents the spec and the list of Issues as a dashboard; the human chooses any Issue; the AI updates the spec on request. Unlike the other two loops it is always started by a human. The flow is modelled in [[ACT-003-resolve]]. This wiki runs its own instance of the loop as the `sys42-resolve` skill ([[BB-006-loop-skills]]). Until 2026-12-01 the loop was called *Clarify* ([[ISS-022-rename-the-clarify-loop-to-resolve|ISS-022]]).

**Distinguish from.** [[DT-003-capture|Capture]] — brings *new* raw input into the spec. [[DT-004-inspect|Inspect]] — only *finds* problems. Resolve neither imports nor detects: it *decides*, with a human ("Inspect finds, Resolve decides"). The **Issue list** is Resolve's input, not Resolve itself ([[ISS-008-clarify-loop-is-referenced-but-undefined|ISS-008]], option 3).

> [!note] Notes
> The source says the loop may also change "the rules/guardrails/constraints". These are the rules Inspect checks against; see [[ISS-009-inspect-vocabulary-collides-with-constraint-type]] for why "constraints" is ambiguous with the Constraint content type.
