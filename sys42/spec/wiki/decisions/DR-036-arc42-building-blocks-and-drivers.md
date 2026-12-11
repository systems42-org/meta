---
id: DR-036
type: decision-record
title: "arc42 enters the metamodel with building blocks and a typed drivers link"
status: accepted
created: 2026-10-19
updated: 2026-12-03
sources: []
related: ["[[DR-035-explicit-metamodel]]", "[[DR-034-decisions-as-madr-records-in-the-wiki]]"]
tags: [decision-record]
aliases: [isaqb-atrium DR-009]
kind: architecture
decided: 2026-10-19
decision-makers: [Gernot Starke]
consulted: []
informed: []
drivers: []
amends: []
superseded-by: []
---

# arc42 enters the metamodel with building blocks and a typed drivers link

> follows [[MADR]]
>
> Code paths on this page refer to the dashboard app in [systems42-dashboard](https://github.com/systems42-org/systems42-dashboard); meta no longer holds the dashboard code ([#38](https://github.com/systems42-org/systems42/issues/38)).

## Context and Problem Statement

The metamodel ([[DR-035-explicit-metamodel|DR-035]]) declared arc42's sections
A1–A5 as `planned`, without types. The goal is to bridge requirements and
architecture: a reader of an architecture decision or a building block should
see which requirements it rests on, and a reader of a requirement which
architecture answers it. The `/metamodel` page and the glossary term network
explain the background. Source: the arc42 template V9.0-EN with help (July
2025), in isaqb-atrium's `raw/arc42-template-EN-withhelp-markdown/`. Decided and built in isaqb-atrium (its DR-009), harvested here.

## Decision Drivers

- Real traceability, but lightweight: no matrix, no mandatory links.
- One statement of the schema; inverses projected, never stored.
- Learn from use in this wiki before adding the remaining arc42 sections.

## Considered Options

1. **Link field:** reuse `related:` vs. a typed `drivers:` field.
2. **Granularity:** one page per building block vs. one page per white box.
3. **Scope:** all five architecture sections at once vs. building blocks first.

## Decision Outcome

Chosen: **a typed `drivers:` field, one page per building block, building
blocks first.**

1. `drivers:` (relation `drivers`, inverse *addressed by*, projected) on decision
   records and building blocks, pointing at goals, use cases, functional
   requirements, quality requirements and constraints. Optional; no lint rule.
2. New type `building-block` (`BB`, `wiki/building-blocks/`, section A2): one
   page per block as a black box; levels via `parent:` (empty, a context page or
   a missing target = level 1); `uses:` (dependencies on blocks and external
   interfaces), `decisions:` (relation `shaped-by`), `location`. A block's white
   box is projected from its children and their `uses:`.
3. Scope & context stays one type in commons C3, shared by requirements and
   architecture; technical interfaces are ordinary external interfaces.
4. Domain terms tie in through `related:` between a block and its glossary terms.
5. A1, A3, A4, A5 stay `planned`; technical debt stays with Issues.

### Consequences

- Good: `/arc42/building-blocks`, block pages with their white box, and an
  "Addressed by" panel on requirement pages; the `/metamodel` graph shows the
  bridge as arrows from A2 and C7 into the requirements sections.
- Good: the next arc42 section is new instance pages, not new constructs.
- Bad: `drivers:` is only as good as its upkeep; nothing flags a block without
  drivers.
- Neutral: existing decision records carry no `drivers:` yet.

### Confirmation

`_system/scripts/metamodel-lint.py` (15 types) and the dashboard tests, among
them `tests/test_building_blocks.py`.

## More Information

Design: `docs/superpowers/specs/2026-10-19-arc42-building-blocks-design.md`.
Built in isaqb-atrium (plan `docs/superpowers/plans/2026-10-19-arc42-building-blocks.md`), harvested here.
