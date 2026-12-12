---
id: DR-039
type: decision-record
title: Use one domain term type
status: accepted
created: 2026-11-17
updated: 2026-12-03
sources: []
related: ["[[DR-027-data-model-projected-from-two-carriers]]"]
tags: [decision-record]
kind: architecture
decided: 2026-11-16
decision-makers: [Gernot Starke, Pete Gerstbach]
consulted: [Peter Hruschka]
amends: ["[[DR-019-data-model-product-and-sum-types]]", "[[DR-035-explicit-metamodel]]"]
superseded-by: []
---

# Use one domain term type

> follows [[MADR]]

## Context and Problem Statement

[[DR-027-data-model-projected-from-two-carriers|DR-027]] keeps terminology and
structure on separate pages. The two pages can drift, and the class diagram
has to decide when an entity page replaces a glossary stub.

## Considered Options

1. Keep two page types and link pages that describe the same concept.
2. Keep one page per concept. Use a stereotype when it carries structure.
3. Keep one page per concept and require an explicit kind for every entry.

## Decision Outcome

Use option 2. A plain term defines a concept and can link to other pages. An
entity, value object or sum type can also carry attributes and named UML
relationships. This supersedes [[DR-027-data-model-projected-from-two-carriers|DR-027]].
The [agreement in issue #36](https://github.com/systems42-org/systems42/issues/36#issuecomment-6958075173)
includes the revised implementation plan.

### Consequences

- C5 owns the terms and the terminology graph. R4 shows the entity diagram
  from the same terms.
- New pages use `DT-`. Migrate Meta first and keep dashboard support for
  legacy project wikis.
- Merge pages that describe the same concept and check that their references
  and attributes survive.

## Note (2026-11-19)

This decision amended DR-023 (the term network as a force graph). DR-023 was retired when the dashboard's requirements moved to systems42-dashboard; the term network is now described there ([FR-040](https://github.com/systems42-org/systems42-dashboard/blob/main/sys42/spec/wiki/functional-requirements/FR-040-two-views-of-the-same-terms.md), [DR-006](https://github.com/systems42-org/systems42-dashboard/blob/main/sys42/spec/wiki/decisions/DR-006-interactive-diagrams-are-projected-on-the-server-and-laid-out-in-the-browser.md)).
