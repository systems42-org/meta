---
id: FR-056
type: functional-requirement
title: Keep every skill loadable by its harness
status: draft
created: 2026-12-12
updated: 2026-12-12
sources: ["[[SRC-051-check-skill-names-and-descriptions-against-the-agent-skills]]"]
related: ["[[QR-002-harness-independence]]", "[[DT-033-skill]]", "[[FR-049-keep-each-loop-s-procedure-in-one-skill]]"]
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
delivery-checked: 2026-12-12T17:46:59+01:00
---

# Keep every skill loadable by its harness

## Story

As a [[STK-008-founders-and-maintainers|maintainer]] I want **`make test` to reject a skill that breaks the Agent Skills spec**, so that **no harness silently skips one of the skills**.

**Acceptance criteria.** > follows [[acceptance-criteria]]

- **Given** a [[DT-033-skill|skill]] whose `name` differs from its folder name **when** `make test` runs **then** it fails and names the skill.
- **Given** a skill whose `name` is longer than 64 characters **when** `make test` runs **then** it fails and names the skill.
- **Given** a skill whose `description` is empty or longer than 1024 characters **when** `make test` runs **then** it fails and names the skill.
- **Given** a skill with an `argument-hint` that meets the rules above **when** `make test` runs **then** the skill passes.

A harness that enforces the spec does not load a skill that breaks it, while another loads it without a warning, so the break goes unnoticed ([[QR-002-harness-independence|QR-002]]).

## Hierarchy

- **Parent:** [[FR-040-evolve-the-method|FR-040]].
- **Children:** none.

> [!note] Open points
> None.
