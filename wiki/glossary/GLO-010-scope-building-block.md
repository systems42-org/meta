---
id: GLO-010
type: glossary-term
title: Scope building block
status: draft
created: 2026-10-13
updated: 2026-10-13
sources: ["[[SRC-008-backlog-structuring-requirements]]"]
related: ["[[GLO-006-building-block]]", "[[GLO-007-building-block-level]]", "[[GLO-009-goal-level]]", "[[FR-005-link-a-requirement-to-a-building-block]]"]
tags: [glossary]
aliases: [system under discussion, SuD, use-case scope]
bounded-context: Systems42 method
agreed: false
stereotype:
---

# Scope building block

**Definition.** The one [[GLO-006-building-block|building block]] that forms the system boundary ("system under discussion") of a use case; every use case has exactly one.

**In context.** Further building blocks that take part in or realize the use case are attached as additional links, not as scope ([[FR-005-link-a-requirement-to-a-building-block|FR-005]]). Example: "Capture a source" is scoped to Systems42 (Level 1); "Render the backlog tile" is scoped to the Dashboard (Level 2).

**Distinguish from.** [[GLO-009-goal-level|Goal level]] — how high the goal sits, independent of scope. The [[CTX-001-systems42-scope|context (scope)]] page — the boundary of the whole system at Level 1, req42 section 03.
