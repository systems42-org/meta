---
id: GLO-005
type: glossary-term
title: Decision record
status: draft
created: 2026-10-13
updated: 2026-10-13
sources: ["[[SRC-007-team-meeting-2026-10-12]]"]
related: ["[[FR-009-decision-records]]", "[[ISS-018-several-adrs-are-requirements-in-disguise]]", "[[0001-record-architecture-decisions]]"]
tags: [glossary]
aliases: [decision, decisions, business decision, architecture decision]
bounded-context: Systems42 method
agreed: false
stereotype:
---

# Decision record

**Definition.** A recorded decision about the system, of one kind:
*architecture*, *business*, or *undefined* when the kind is unclear.

**In context.** Decided at the team meeting of 2026-10-12: architecture
decisions (ADRs) and business decisions share one category, *Decisions*, shown
in the dashboard's Commons area, because telling the two apart is often hard and
rarely matters. Specified as [[FR-009-decision-records|FR-009]].

**Distinguish from.** *Requirement* — a decision records a choice made among
alternatives; a standing rule or wanted capability is a requirement, even when it
was once filed as an ADR
([[ISS-018-several-adrs-are-requirements-in-disguise|ISS-018]]). The method
ADRs under `_system/adr/` record decisions about this wiki's own schema.

> [!note] Notes
> Until FR-009 ships, this wiki still records its own decisions as ADRs
> ([[0001-record-architecture-decisions|ADR-0001]]).
