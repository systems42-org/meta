---
id: FR-047
type: functional-requirement
title: Offer a shared skill retrospective in Meta
status: draft
created: 2026-12-06
updated: 2026-12-06
sources: ["[[SRC-046-project-conventions-and-meta-retrospectives]]"]
related: ["[[FR-046-apply-project-specific-conventions]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-040-evolve-the-method]]"]
building-blocks: []
priority: Should
release: unscheduled
lane: platform
order:
goal: []
delivery: implemented
delivery-checked: 2026-12-06T16:47:15+01:00
---

# Offer a shared skill retrospective in Meta

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-008-founders-and-maintainers|maintainer]] I want the agent to offer a shared retrospective when a Systems42 skill run in Meta ends, so that concrete lessons from the run can improve the skills involved.

**Acceptance criteria.** > follows [[acceptance-criteria]]

- When a Systems42 skill run ends in Meta, the agent offers one optional retrospective. If several skills participated, the invitation names them all.
- When the human accepts, the agent reviews the run with them. If they identify a concrete skill improvement, the agent can automatically draft an issue describing what happened and the proposed change.
- Meta's retrospective invitation is a local convention under [[FR-046-apply-project-specific-conventions|FR-046]]. It stays in Meta when another project is created or synced from Meta.

## Hierarchy

- **Parent:** [[FR-040-evolve-the-method|FR-040]].
