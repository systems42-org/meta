---
id: DR-004
type: decision-record
title: "Semantic anchors as shared methodological standards"
status: accepted
created: 2026-05-23
updated: 2026-12-12
sources: []
related: []
tags: [decision-record]
aliases: [ADR-0004]
kind: architecture
decided: 2026-05-23
decision-makers: []
consulted: []
informed: []
amends: []
superseded-by: []
---

# Semantic anchors as shared methodological standards

> follows [[MADR]] · migrated from `_system/adr/0004-semantic-anchors.md` (ADR-0004) on 2026-10-17

## Context and Problem Statement
We reuse methodological standards across the wiki — goal frames (SMART, PAM), the
user-story format, story quality (INVEST), prioritization (MoSCoW). Embedding these
only inside templates duplicates their definitions and makes them uncitable;
putting them in the glossary pollutes domain vocabulary with method.

## Considered Options

Not recorded at the time.

## Decision Outcome
We will keep these as **semantic anchors** in `sys42/method/anchors/`, one file each,
referenced by alias (`[[SMART]]`) rather than a numeric ID. They are method, not
ingested knowledge. Templates and instances cite anchors instead of restating them.
Each anchor carries a checklist; the agent applies it **advisorily** during ingest
and audit, raising an Issue for misfits rather than blocking or rewriting.

### Consequences
One source of truth per standard, citable and enforceable, kept out of both
`_templates/` (shape) and `wiki/glossary/` (domain vocabulary). Adding or changing
an anchor is a deliberate, ADR-worthy act. Advisory enforcement keeps the
"agent flags, human decides" principle intact.
