---
id: FR-049
type: functional-requirement
title: Keep each loop's procedure in one skill
status: draft
created: 2026-12-08
updated: 2026-12-11
sources: ["[[SRC-048-a-loop-s-procedure-belongs-in-its-skill]]", "[[SRC-049-how-systems42-is-delivered-installed-into-a-repository]]"]
related: ["[[QR-002-harness-independence]]", "[[QR-010-small-agent-context]]", "[[DT-003-capture]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-040-evolve-the-method]]"]
building-blocks: ["[[BB-006-loop-skills]]"]
priority: Should
lane: platform
order:
goal: []
delivery: implemented
delivery-checked: 2026-12-08T11:51:22+01:00
---

# Keep each loop's procedure in one skill

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-008-founders-and-maintainers|maintainer]] I want **each loop's procedure in exactly one skill**, so that **a change to a loop is made in one place and reaches every harness the same way**.

**Acceptance criteria.** > follows [[acceptance-criteria]]

- Every loop (Bootstrap, Capture, Implement, Inspect, Recover, Report, Resolve) can be started through its own skill, by command or in plain language.
- No procedure step exists in two places. A rule that applies to every edit stands once, in the instructions every run reads.
- The skills' names do not collide with a host repository's own skills.
- The opening round before writing is part of Capture. No separate skill claims the same request.

The third criterion follows from installing Systems42 into an existing repository with its own skills ([[FR-052-install-systems42-into-an-existing-repository-without-changi|FR-052]]).

## Hierarchy

- **Parent:** [[FR-040-evolve-the-method|FR-040]].
- **Children:** none.
