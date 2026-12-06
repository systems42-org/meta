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
delivery-checked: 2026-12-06T17:52:53+01:00
---

# Offer a shared skill retrospective in Meta

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-008-founders-and-maintainers|maintainer]] I want the agent to offer a shared retrospective when a Systems42 skill run in Meta ends, so that concrete lessons from the run can improve the skills involved.

**Acceptance criteria.** > follows [[acceptance-criteria]]

- After the entire Systems42 skill run in Meta completes and its result is committed, the agent offers one optional retrospective naming all participating skills. An outstanding approval, required push, or required PR opening postpones the invitation. This includes Recover and Report. A run without a commit ends without an invitation.
- When the human accepts, the agent reviews the run with them. If they identify a concrete skill improvement, the agent can automatically draft an issue describing what happened and the proposed change.
- Meta's retrospective invitation is a local convention under [[FR-046-apply-project-specific-conventions|FR-046]]. It stays in Meta when another project is created or synced from Meta.

## Hierarchy

- **Parent:** [[FR-040-evolve-the-method|FR-040]].
