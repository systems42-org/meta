---
id: DR-002
type: decision-record
title: "Content-type taxonomy"
status: accepted
created: 2026-05-23
updated: 2026-12-02
sources: []
related: ["[[DR-042-diagrams-in-a-text-syntax-replace-activity-models]]"]
tags: [decision-record]
aliases: [ADR-0002]
kind: architecture
decided: 2026-05-23
decision-makers: []
consulted: []
informed: []
amends: []
superseded-by: []
---

# Content-type taxonomy

> follows [[MADR]] · migrated from `_system/adr/0002-content-type-taxonomy.md` (ADR-0002) on 2026-10-17

## Context and Problem Statement
A requirements knowledge base needs a typed vocabulary so the agent files
consistently and the graph stays navigable. We draw on established models: DDD
(ubiquitous language, bounded contexts), arc42 (constraints, quality), ISO 25010
(quality attributes), and ATAM (quality scenarios).

## Considered Options

Not recorded at the time.

## Decision Outcome
We will use ten wiki content types — glossary term, stakeholder, data model,
activity model, use case, user story, feature, quality requirement, constraint,
issue — plus a `source` provenance type in `raw/`. Each has a template in
`_templates/` and a folder in `wiki/`. IDs follow `TYPE-NNN`.

> Amended by [[DR-042-diagrams-in-a-text-syntax-replace-activity-models|DR-042]]
> (2026-12-02): the activity model is no longer a type. Diagrams in a text
> syntax took its place.

### Consequences
Predictable filing and strong cross-linking. The taxonomy is opinionated; adding or
splitting a type requires a new ADR. Quality requirements carry an ATAM scenario so
they stay testable rather than vague.
