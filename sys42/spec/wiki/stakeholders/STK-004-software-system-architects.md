---
id: STK-004
type: stakeholder
title: Software/System Architects
status: draft
created: 2026-10-06
updated: 2026-10-06
sources: ["[[SRC-001-stakeholder-initial-version]]"]
related: ["[[GOAL-001-systems42-vision]]", "[[FR-035-recover-requirements-and-architecture-from-existing-code]]", "[[FR-036-recover-a-scope-into-a-recovery-report]]"]
tags: [stakeholder]
aliases: ["Software Architects", "System Architects"]
role: Architect
influence: high
interest: medium
provides: ["quality attribute scenarios and constraints", "architecture decision records"]
receives: ["quality requirements", "constraints", "the context/scope boundary"]
nature: person
context-role:
---

# Software/System Architects

**Snapshot.** Own the solution-space decisions a req42-specified system hands
off to — quality requirements, constraints, and architecture itself (req42's
counterpart, arc42). The raw source listed "Software Architects" and "System
Architects" as two separate roles; the human decided (ingest session,
2026-10-06) to merge them into one persona for this vault, since no distinct
concern was given for either.

**Goals.** > follows [[PAM]]
- Get quality requirements and constraints that are concrete and testable
  enough to design against, instead of vague adjectives.
- Keep architecture decisions traceable back to the goals and constraints that
  drove them, so the spec stays the single source of truth
  ([[DT-001-living-spec]]) instead of living only in diagrams or heads.

**Concerns / pains.**
- Quality requirements shipped with no measure (`testable: false`), forcing
  architecture decisions on guesswork.
- Spec drift forcing re-architecture work that a living spec was meant to
  prevent.

**Interactions.** None captured yet — no direct requirement links are recorded in
this vault yet.

> [!assumption] Goals/concerns above are inferred from the role's standard
> function in req42/arc42, not sourced from the raw material (which names the
> role only). Correct or replace as needed.
