---
id: FR-054
type: functional-requirement
title: Name the code repository of a delivery
status: draft
created: 2026-12-11
updated: 2026-12-11
sources: ["[[SRC-049-how-systems42-is-delivered-installed-into-a-repository]]"]
related: ["[[DR-048-one-living-spec-per-system-in-a-home-repository]]", "[[FR-031-track-requirement-delivery]]", "[[DT-037-home-repository]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-029-implement-requirements]]"]
building-blocks: []
priority: Could
lane: backbone
order:
goal: ["[[GOAL-004-spec-and-code-in-sync]]"]
delivery:
delivery-checked:
---

# Name the code repository of a delivery

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-002-requirements-engineers|requirements engineer]] I want **a requirement's delivery to name the code repository and commit it was built in**, so that **I can check a delivery that lies outside the spec's repository**.

**Acceptance criteria.** > follows [[acceptance-criteria]]

- **Given** a requirement is delivered in a code repository other than the [[DT-037-home-repository|home repository]] **when** its delivery is recorded ([[FR-031-track-requirement-delivery|FR-031]]) **then** the delivery evidence names that repository and the commit.
- **Given** delivery evidence names no repository **when** someone reads it **then** it refers to the home repository.

## Hierarchy

- **Parent:** [[FR-029-implement-requirements|FR-029]].
- **Children:** none.

> [!note] Open points
> - Where the repository and commit are recorded is open: a commit trailer, a field on the requirement page, or the pull request.
