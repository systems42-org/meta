---
id: DR-003
type: decision-record
title: "Issues as a first-class meta-type"
status: accepted
created: 2026-05-23
updated: 2026-10-17
sources: []
related: []
tags: [decision-record]
aliases: [ADR-0003]
kind: architecture
decided: 2026-05-23
decision-makers: []
consulted: []
informed: []
amends: []
superseded-by: []
---

# Issues as a first-class meta-type

> follows [[MADR]] · migrated from `_system/adr/0003-issues-as-meta-type.md` (ADR-0003) on 2026-10-17

## Context and Problem Statement
Requirements work is mostly about resolving uncertainty: open questions,
contradictions between sources, gaps, ambiguities, untestable quality goals. If the
agent silently resolves these, the human loses sight of what's actually decided.

## Considered Options

Not recorded at the time.

## Decision Outcome
We will treat **Issue** as a content type that cross-cuts all others. Every Issue
links the pages it affects via `related:`. The agent raises an Issue rather than
picking a side on any contradiction or judgment call. Issues are filed in
`wiki/issues/` like any other type — there is no standing dashboard; the current
view is produced on demand via an "open issues" report.

### Consequences
The "state of unknowns" is captured rather than lost, and an open-issues report
surfaces it on demand. Issues stay symmetric with every other content type — no
special storage or maintenance. Slightly more issues to triage, which is the point:
they represent real decisions the human owns. ("Meta" here is behavioral — issues
cross-cut and annotate the other types — not structural.)
