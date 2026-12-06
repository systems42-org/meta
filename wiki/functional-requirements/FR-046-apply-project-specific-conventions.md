---
id: FR-046
type: functional-requirement
title: Apply project-specific conventions
status: draft
created: 2026-12-06
updated: 2026-12-06
sources: ["[[SRC-046-project-conventions-and-meta-retrospectives]]"]
related: ["[[FR-047-offer-a-shared-skill-retrospective-in-meta]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-040-evolve-the-method]]"]
building-blocks: ["[[BB-004-product-export-and-sync]]"]
priority: Should
release: unscheduled
lane: platform
order:
goal: []
delivery: implemented
delivery-checked: 2026-12-06T17:59:11+01:00
---

# Apply project-specific conventions

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-002-requirements-engineers|requirements engineer]] I want to define written conventions for my project, so that Systems42 skills follow our way of working and the project retains its rules across method updates.

**Acceptance criteria.** > follows [[acceptance-criteria]]

- When a Systems42 skill starts, the agent reads the active project's conventions if present and applies those relevant to the run. A project without local conventions uses the shared method.
- When a project convention supplements the shared method, the agent applies both. When a project convention names the decision or constraint supporting a deviation, the agent applies that deviation in the project.
- When a project receives a method sync, its local conventions stay intact. A newly created project starts without the source project's local conventions.

## Hierarchy

- **Parent:** [[FR-040-evolve-the-method|FR-040]].
