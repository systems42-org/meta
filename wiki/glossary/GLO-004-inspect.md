---
id: GLO-004
type: glossary-term
title: Inspect
status: draft
created: 2026-10-06
updated: 2026-10-16
sources: ["[[raw/sources/SRC-006-inspect-loop-definition]]"]
related: ["[[ACT-002-inspect]]", "[[GLO-003-capture]]", "[[ISS-009-inspect-vocabulary-collides-with-constraint-type]]", "[[GLO-020-clarify]]", "[[ISS-008-clarify-loop-is-referenced-but-undefined]]"]
tags: [glossary]
aliases: [inspect loop, inspection, audit]
bounded-context: Systems42 method
agreed: false
stereotype:
---

# Inspect

**Definition.** The loop in which the AI checks the content of the Systems42 spec against predefined rules (guardrails) and adds every finding to the list of Issues for humans to clarify.

**In context.** Inspect is the quality loop of a Systems42 spec: it never adds new requirements knowledge, it only judges what [[GLO-003-capture|Capture]] has already filed. It runs either automatically — after a capture, or at fixed intervals — or when a human explicitly asks for it. Its output feeds [[GLO-020-clarify|Clarify]]. This wiki runs its own instance of the loop as `_system/workflows/inspect.md` (the structural edge check, `relations.md`, is part of it); the loop's flow is modelled in [[ACT-002-inspect]]. Until [[0030-rename-audit-loop-to-inspect|ADR-0030]] the loop was called *audit*.

**Distinguish from.** [[GLO-003-capture|Capture]] — brings raw input *into* the spec; Inspect only checks what is there. [[GLO-020-clarify|Clarify]] — the human-driven loop that answers the Issues Inspect raises ([[ISS-008-clarify-loop-is-referenced-but-undefined]]). *Constraint* (the content type, a limit on the solution space) — **not** what the source means by "rules/guardrails/constraints", which are the rules the spec itself is checked against; see [[ISS-009-inspect-vocabulary-collides-with-constraint-type]].

> [!note] Notes
> The source says "time-triggered (e.g. after capture or at certified intervals)". "After capture" is an *event* trigger, not a time trigger, so the definition above separates automatic (event or schedule) from explicit human triggering. "Certified intervals" is read as a dictation slip for *certain intervals*. Whether the list of Issues is a *backlog* is the author's own open question ("backlog?") and is not settled here.
