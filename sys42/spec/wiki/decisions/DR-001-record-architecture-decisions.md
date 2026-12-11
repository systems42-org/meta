---
id: DR-001
type: decision-record
title: "Record architecture decisions"
status: deprecated
created: 2026-05-23
updated: 2026-10-17
sources: []
related: []
tags: [decision-record]
aliases: [ADR-0001]
kind: architecture
decided: 2026-05-23
decision-makers: []
consulted: []
informed: []
amends: []
superseded-by: ["[[DR-034-decisions-as-madr-records-in-the-wiki]]"]
---

# Record architecture decisions

> follows [[MADR]] · migrated from `_system/adr/0001-record-architecture-decisions.md` (ADR-0001) on 2026-10-17

## Context and Problem Statement
The structure of this wiki (content types, ID scheme, workflows) will evolve as we
learn what fits the domain. Undocumented structural changes cause agent drift and
human confusion.

## Considered Options

Not recorded at the time.

## Decision Outcome
We will record every structural decision as an ADR in `_system/adr/`, using the
Nygard format (`0000-template.md`). The agent must consult ADRs before changing
conventions and write a new ADR when it does.

### Consequences
A durable rationale trail. Slightly more ceremony per structural change — accepted
as cheap insurance against incoherence.
