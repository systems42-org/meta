---
id: DR-038
type: decision-record
title: Model functional requirements through notation-specific levels
status: draft
created: 2026-10-27
updated: 2026-10-27
sources: ["[[SRC-012-functional-requirement-level-and-notation]]"]
related: ["[[FR-003-configurable-requirements-hierarchy]]", "[[FR-005-link-a-requirement-to-a-building-block]]", "[[FR-023-requirements-schemas]]", "[[GLO-013-requirement-notation]]", "[[ISS-019-use-cases-folder-redundant]]"]
tags: [decision-record]
aliases: []
kind: architecture
decided: 2026-10-27
decision-makers: [Peter Gerstbach]
consulted: []
informed: []
drivers: ["[[FR-003-configurable-requirements-hierarchy]]", "[[FR-023-requirements-schemas]]"]
amends: ["[[DR-012-functional-requirement-stereotypes]]", "[[DR-035-explicit-metamodel]]"]
superseded-by: []
---

# Model functional requirements through notation-specific levels

> follows [[MADR]]

## Context and Problem Statement

The current functional-requirement type uses `stereotype: epic | feature | story` for hierarchy levels, while use cases are kept in a separate type. Other writing forms are requirements in [[FR-023-requirements-schemas|FR-023]]. This mixes level and writing form, makes use cases a parallel type, and cannot represent notations with different level vocabularies cleanly.

## Decision Drivers

- Keep every functional requirement, including use cases, in one page type and one hierarchy graph.
- Let each notation define the writing form and the levels it supports.
- Keep requirement level independent of depth in the `parent:` graph.
- Distinguish assignment to a Building Block from traceability to the requirements that drive it.

## Considered Options

1. Keep the fixed FR stereotypes and a separate use-case type.
2. Use one FR type but keep a single hierarchy vocabulary separate from writing forms.
3. Use one FR type with notation-specific levels and body templates; store both `notation:` and `level:` on each requirement.

## Decision Outcome

Chosen option: **one functional-requirement type with notation-specific levels**. Each FR records its notation and one of that notation's levels. The notation defines its ordered levels and writing form; project or Building-Block defaults select a notation, and an explicit per-FR selection overrides those defaults. The default is Agile. For a use-case notation, the available levels are `kite`, `sea`, and `fish`; new use-case requirements receive `FR-NNN` IDs.

The `parent:` relation remains a graph and can skip levels. A requirement level is stored, not derived from that graph. One notation file defines the notation's levels, additional fields, anchors and page body; no separate template copy is maintained. Custom notation files under `_templates/notations/custom-*.md` survive `make sync` and are not harvested back to the product repository.

A requirement's `building-blocks:` assignment means `concerns`; a Building Block's `drivers:` list means its linked requirements `drive` it. These relationships are distinct and may both connect the same pair.

The project-wide `altitude-scale` construct is removed; Cockburn's goal levels remain defined within use-case notation. The canonical term is **requirement notation**; **requirements schema** is a synonym.

### Consequences

- Good: Use cases join the FR type and all notations participate in the same FR projections.
- Good: each notation may define levels and sections that fit its writing form; explicit per-FR choices can override defaults.
- Bad: the FR type, templates, metamodel readers, lint and projections require coordinated implementation and migration.
- Open: whether Activity Models remain stored or Activity Diagrams become projections stays on [[ISS-019-use-cases-folder-redundant|ISS-019]].

## Implementation status

Not realized yet. This record defines the requirements only. The functional-requirement type still carries `stereotype:`, use cases are still a separate type, and `altitude-scale` is still in the metamodel, templates, readers, lint and dashboard. Until the implementation PR lands, those are the current state, and "removed" and "replaced" above describe the target.

## More Information

The source records that this proposal was to be discussed with Peter Hruschka and Gernot Starke. That consultation is not recorded here. This draft captures the choices confirmed during the Capture grilling; the unresolved Activity Model question remains open on [[ISS-019-use-cases-folder-redundant|ISS-019]].
