---
id: DT-024
type: domain-term
title: Use-case slice
status: draft
created: 2026-10-27
updated: 2026-10-27
sources:
- '[[SRC-013-implement-loop-definition]]'
related:
- '[[DT-009-goal-level]]'
- '[[DT-021-implement-loop]]'
- '[[DT-022-delivery-status]]'
- '[[FR-024-write-requirements-as-cockburn-style-use-cases]]'
tags:
- domain-term
aliases:
- GLO-024
- GLO-024-use-case-slice
bounded-context: Systems42 requirements workflow
agreed: false
stereotype: null
---

# Use-case slice

**Definition.** A selected part of a use-case requirement's flow that can be implemented and checked in one Implement run.

**In context.** A slice can be the main flow plus one extension. A use case may remain `partial` while further slices are built and checked.

**Distinguish from.** A release slice is a planning grouping in story mapping; a use-case slice is part of a flow, not a release lane.
