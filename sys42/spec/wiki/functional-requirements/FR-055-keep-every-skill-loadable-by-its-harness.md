---
id: FR-055
type: functional-requirement
title: Keep every skill loadable by its harness
status: draft
created: 2026-12-12
updated: 2026-12-12
sources: ["[[SRC-050-check-skill-names-and-descriptions-against-the-agent-skills]]"]
related: ["[[QR-002-harness-independence]]", "[[DT-033-skill]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-040-evolve-the-method]]"]
building-blocks: ["[[BB-006-loop-skills]]"]
priority: Should
lane: platform
order:
goal: []
delivery:
delivery-checked:
---

# Keep every skill loadable by its harness

## Story

As a [[STK-008-founders-and-maintainers|maintainer]] I want **the tests to reject a skill that breaks the Agent Skills spec**, so that **no harness silently skips one of the skills**.

**Acceptance criteria.** > follows [[acceptance-criteria]]

- `make test` fails when a skill's `name` differs from its folder name.
- `make test` fails when a skill's `name` is longer than 64 characters.
- `make test` fails when a skill's `description` is empty or longer than 1024 characters.
- A skill with an `argument-hint` passes.

A [[DT-033-skill|skill]] is checked because a harness that enforces the spec does not load one that breaks it, while others load it without a warning ([[QR-002-harness-independence|QR-002]]).

## Hierarchy

- **Parent:** [[FR-040-evolve-the-method|FR-040]].
- **Children:** none.

> [!note] Open points
> None.
