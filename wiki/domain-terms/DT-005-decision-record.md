---
id: DT-005
type: domain-term
title: Decision record
status: draft
created: 2026-10-13
updated: 2026-10-17
sources:
- '[[SRC-007-team-meeting-2026-10-12]]'
related:
- '[[FR-009-decision-records]]'
- '[[ISS-018-several-adrs-are-requirements-in-disguise]]'
- '[[DR-001-record-architecture-decisions]]'
tags:
- domain-term
aliases:
- decision
- decisions
- business decision
- architecture decision
- GLO-005
- GLO-005-decision-record
bounded-context: Systems42 method
agreed: false
stereotype: null
---

# Decision record

**Definition.** A recorded decision about the system, of one kind:
*architecture*, *business*, or *undefined* when the kind is unclear.

**In context.** Decided at the team meeting of 2026-10-12: architecture
decisions (ADRs) and business decisions share one category, *Decisions*, shown
in the dashboard's Commons area, because telling the two apart is often hard and
rarely matters. Specified as [[FR-009-decision-records|FR-009]]; recorded in
`wiki/decisions/` as `DR-NNN` in the [[MADR]] shape
([[DR-034-decisions-as-madr-records-in-the-wiki|DR-034]]).

**Distinguish from.** *Requirement* — a decision records a choice made among
alternatives; a standing rule or wanted capability is a requirement, even when it
was once filed as an ADR
([[ISS-018-several-adrs-are-requirements-in-disguise|ISS-018]]). A record
qualifies only if it is cross-cutting, expensive to reverse and a real choice
among named alternatives. *ADR* — the former name and format (Nygard, in
`_system/adr/`) of this wiki's decisions; each kept its number as `DR-NNN`.

> [!note] Notes
> In this wiki Systems42 is the system being specified, so decisions about its
> schema are decision records too
> ([[CON-003-systems42-is-built-with-systems42|CON-003]]).
