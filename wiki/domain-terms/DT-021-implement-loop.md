---
id: DT-021
type: domain-term
title: Implement loop
status: draft
created: 2026-10-27
updated: 2026-11-25
sources:
- '[[SRC-013-implement-loop-definition]]'
- '[[SRC-039-verify-delivery-of-already-built-stories]]'
related:
- '[[DT-003-capture]]'
- '[[DT-004-inspect]]'
- '[[DT-020-clarify]]'
- '[[DT-022-delivery-status]]'
- '[[ACT-004-implement]]'
- '[[FR-029-implement-requirements]]'
- '[[DT-025-recover-loop]]'
- '[[FR-039-verify-the-delivery-of-a-story-that-is-already-built]]'
tags:
- domain-term
aliases:
- Implement
- GLO-021
- GLO-021-implement-loop
bounded-context: Systems42 requirements workflow
agreed: false
stereotype: null
---

# Implement loop

**Definition.** The Implement loop turns a human-selected functional requirement or use-case slice into a reviewed deliverable, with an approved plan and checked evidence.

**In context.** Implement follows the specification into a branch and pull request. It complements [[DT-003-capture|Capture]], [[DT-004-inspect|Inspect]] and [[DT-020-clarify|Clarify]], and updates the requirement's [[DT-022-delivery-status|delivery status]].

A **verify run** is a lighter run of the loop for stories that are already built: it checks their acceptance criteria and records delivery, with no plan, branch or build ([[FR-039-verify-the-delivery-of-a-story-that-is-already-built|FR-039]]).

**Distinguish from.** A software implementation activity can happen without the Implement loop; the loop adds requirement selection, readiness, approval, traceability and evidence.
