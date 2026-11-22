---
id: DR-040
type: decision-record
title: Model arc42 sections 4, 6, 7 and 8 as one content type each
status: draft
created: 2026-11-21
updated: 2026-11-21
sources: ["[[SRC-038-arc42-template-v9-en-with-help]]"]
related: ["[[CON-004-architecture-documented-with-arc42]]", "[[DR-036-arc42-building-blocks-and-drivers]]", "[[DR-035-explicit-metamodel]]"]
tags: [decision-record]
kind: architecture
decided: 2026-11-21
decision-makers: [Gernot Starke]
consulted: []
informed: []
drivers: ["[[CON-004-architecture-documented-with-arc42]]"]
amends: []
superseded-by: []
---

# Model arc42 sections 4, 6, 7 and 8 as one content type each

> follows [[MADR]]

## Context and Problem Statement

The metamodel had only arc42 section 5 (A2, [[DR-036-arc42-building-blocks-and-drivers|DR-036]]);
A1, A3, A4 and A5 were `planned`. The dashboard needs them
([meta issue #57](https://github.com/systems42-org/meta/issues/57)). Sections
1–3 and 9–12 are already commons and must not be duplicated.

## Considered Options

- **Section 4:** (1) a `solution-strategy` type that links decision records;
  (2) a projection over decision records flagged `strategic`; (3) a section in
  the context page.
- **Section 6:** (1) a `runtime-scenario` type; (2) extend activity models with
  building-block participants.
- **Section 7:** (1) a `deployment-node` type with levels, `hosts:` and
  `connects:`; (2) one deployment-view page per environment.
- **Section 8:** (1) a `crosscutting-concept` type; (2) no type, concepts as
  decision records or constraints.

## Decision Outcome

Option 1 each: `solution-strategy` (SOL), `runtime-scenario` (RS),
`deployment-node` (DN), `crosscutting-concept` (CC). Each links what exists
instead of restating it: decision records via `decisions:`, requirements via
`drivers:` and `realizes:`, building blocks via `participants:`, `hosts:` and
`applies-to:`. The deployment diagram is a projection, like the white box.

### Consequences

- Good: arc42 sections 1–12 all have a home; the dashboard can show them.
- Good: requirements view (activity model, FR) and architecture view (runtime
  scenario) stay apart but linked.
- Bad: four more types to learn; "crosscutting concept" must never be
  shortened to "concept", which is a domain term.
- A projection cannot explain *why*, so section 4 stays hand-written prose,
  kept short.
