---
id: DR-040
type: decision-record
title: Model arc42 sections 4, 6, 7 and 8 as one content type each
status: accepted
created: 2026-11-21
updated: 2026-12-03
sources: ["[[SRC-038-arc42-template-v9-en-with-help]]"]
related: ["[[CON-004-architecture-documented-with-arc42]]", "[[DR-036-arc42-building-blocks-and-drivers]]", "[[DR-035-explicit-metamodel]]", "[[DR-042-diagrams-in-a-text-syntax-replace-activity-models]]"]
tags: [decision-record]
kind: architecture
decided: 2026-11-21
decision-makers: [Gernot Starke]
consulted: [Peter Gerstbach]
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
([meta issue #57](https://github.com/systems42-org/systems42/issues/57)). Sections
1–3 and 9–12 are already commons and must not be duplicated.

Prior art: isaqb-atrium already modelled A3–A5 in its
[DR-010](https://github.com/systems42-org/isaqb-atrium/blob/main/wiki/decisions/DR-010-arc42-deployment-runtime-concepts.md)
([isaqb-atrium#4](https://github.com/systems42-org/isaqb-atrium/pull/4)), and
systems42-dashboard renders that schema (`/arc42/deployment`, `/arc42/runtime`,
`/arc42/concepts`). It was never harvested into meta.

## Considered Options

1. **Harvest atrium DR-010 as it is:** types `concept`, `runtime-scenario`,
   `deployment-node`; no section 4.
2. **Fresh types from the arc42 template** with body-prose steps and plain
   links (the first draft of this record).
3. **Atrium's field structure under adjusted names, plus section 4.**
- Per section, also weighed: section 4 as a projection over flagged decision
  records, or a section in the context page; section 6 as an extension of
  activity models; section 7 as one page per environment.

## Decision Outcome

Option 3: `solution-strategy` (SOL), `runtime-scenario` (RS),
`deployment-node` (DN), `crosscutting-concept` (CC).

Taken over from atrium DR-010:
- structured `steps: [{from, to, message, note?}]`; the sequence diagram is
  projected from them, never drawn;
- deployment `stereotype: environment | host | container | service`,
  `technology:`, `connects: [{to, protocol?, note?}]`;
- concept `category:` and `applies-to:` for blocks and nodes, with the
  inverse *governed by*;
  > Amended 2026-12-02 ([meta#106](https://github.com/systems42-org/systems42/issues/106)):
  > the inverse is called *concepts applied*, and a deployment node names no
  > `drivers:`; its rationale runs through `decisions:`.
- `state: outdated | current | planned | target` (empty = target) and
  `superseded-by:` on every architecture page, building blocks included, so
  one diagram shows current and target. `status` stays the page's maturity.
- the advisory rule that runtime steps between blocks match `uses:`.

Not taken over, and why:
- `concept` → `crosscutting-concept`, folder `wiki/crosscutting-concepts/`: a
  glossary concept is a domain term. The dashboard has to follow.
- the runtime scenario's `drivers:` → `realizes:`, limited to the FR or
  activity model it carries out; it names the bridge between the two views.
  > Amended by [[DR-042-diagrams-in-a-text-syntax-replace-activity-models|DR-042]]
  > (2026-12-02): activity models became diagrams, and `realizes:` names only the FR.
- section 4 is new: atrium had none. A solution strategy is hand-written,
  because a projection cannot explain why; it links the decision records and
  never restates them. A current and a target strategy are two pages.
- DR-010's amendment of atrium's DR-004 (naming technology) is atrium's own
  matter and not needed here.

### Consequences

- Good: arc42 sections 1–12 all have a home; the existing dashboard views fit
  with two renames (folder, `realizes:`).
- Good: requirements view and architecture view stay apart but linked.
- Bad: `state:` needs upkeep; a stale `current` misleads.
- Bad: four more types to learn; "crosscutting concept" must never be shortened
  to "concept".
