---
id: DT-022
type: domain-term
title: Delivery status
status: draft
created: 2026-10-27
updated: 2026-10-27
sources:
- '[[SRC-013-implement-loop-definition]]'
related:
- '[[DT-021-implement-loop]]'
- '[[DT-023-implementation-baseline]]'
- '[[FR-031-track-requirement-delivery]]'
- '[[FR-032-detect-requirement-drift]]'
- '[[DT-017-report-brief]]'
tags:
- domain-term
aliases:
- delivery
- GLO-022
- GLO-022-delivery-status
bounded-context: Systems42 requirements workflow
agreed: false
stereotype: null
---

# Delivery status

**Definition.** A direct, requirement-level record of whether a functional requirement has been implemented and checked.

**In context.** The v1 values are absent (not recorded), `partial` (a use-case slice is implemented), `implemented`, `outdated` (the requirement changed since it was checked), and `removed` (its implementation was removed). Delivery status is separate from the page's maturity `status`.

**Distinguish from.** `release` is a planning field. Report delivery, scheduling, permissions and performance are behaviours or quality requirements, not this implementation status ([[DT-017-report-brief]]).
