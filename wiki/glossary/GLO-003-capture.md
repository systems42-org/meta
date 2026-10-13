---
id: GLO-003
type: glossary-term
title: Capture
status: draft
created: 2026-10-06
updated: 2026-10-13
sources: ["[[raw/sources/SRC-005-capture-loop-definition]]"]
related: ["[[ACT-001-capture]]", "[[GLO-004-inspect]]", "[[ISS-008-clarify-loop-is-referenced-but-undefined]]"]
tags: [glossary]
aliases: [capture loop, ingest]
bounded-context: Systems42 method
agreed: false
stereotype:
---

# Capture

**Definition.** The loop in which humans provide raw input and trigger the AI to fill the Systems42 spec: the input is transformed into clean, uniform markdown, filed into the spec chapters it belongs to and cross-linked, and whatever cannot be filed becomes questions or Issues for a human to answer.

**In context.** Capture is the entry point of all requirements knowledge into a Systems42 spec. This wiki runs its own instance of the loop as `_system/workflows/capture.md`; the loop's flow is modelled in [[ACT-001-capture]]. Until [[0029-rename-ingest-loop-to-capture|ADR-0029]] the loop was called *ingest*; the storage folder `raw/ingested/` still carries that name.

**Distinguish from.** [[GLO-004-inspect|Inspect]] — checks the spec against its guardrails and raises findings; never adds knowledge, only judges what Capture filed. *Clarify* — the loop that answers the questions Capture leaves behind; referenced by the source, its own source is in the inbox but not yet captured, see [[ISS-008-clarify-loop-is-referenced-but-undefined]].

> [!note] Notes
> "Spec chapters" in the source are read as the req42 sections ([[req42]]) and arc42 sections; confirmation from the team is pending.
