---
id: FR-053
type: functional-requirement
title: Name the code repositories a spec covers
status: draft
created: 2026-12-11
updated: 2026-12-11
sources: ["[[SRC-049-how-systems42-is-delivered-installed-into-a-repository]]"]
related: ["[[DR-048-one-living-spec-per-system-in-a-home-repository]]", "[[DT-037-home-repository]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-050-install-systems42-into-a-repository]]"]
building-blocks: []
priority: Should
lane: backbone
order:
goal: []
delivery:
delivery-checked:
---

# Name the code repositories a spec covers

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-004-software-system-architects|software architect]] I want **to name the code repositories my system's spec covers**, so that **Implement and Recover work on the repository where each part of the code lives**.

**Acceptance criteria.** > follows [[acceptance-criteria]]

- **Given** a system whose code lies in several repositories **when** the architect names them in the project config **then** [[FR-029-implement-requirements|Implement]] and [[FR-035-recover-requirements-and-architecture-from-existing-code|Recover]] offer each of them as the repository to work in, and read and change code only in the one chosen.
- **Given** the project config names no code repository **when** Implement or Recover runs **then** the [[DT-037-home-repository|home repository]] is the only code repository.

## Hierarchy

- **Parent:** [[FR-050-install-systems42-into-a-repository|FR-050]].
- **Children:** none.

> [!note] Open points
> - Whether a code repository that is not the home repository gets anything installed, such as a pointer to the home repository in its agent instructions, is open.
