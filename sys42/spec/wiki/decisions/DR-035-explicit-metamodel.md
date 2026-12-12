---
id: DR-035
type: decision-record
title: "The metamodel is explicit, one page per construct in sys42/method/metamodel/"
status: accepted
created: 2026-10-19
updated: 2026-12-12
sources: []
related: ["[[DR-002-content-type-taxonomy]]", "[[DR-018-projections-from-typed-edges]]", "[[DR-031-product-export-via-allow-list-script]]", "[[DR-034-decisions-as-madr-records-in-the-wiki]]"]
tags: [decision-record]
aliases: [isaqb-atrium ADR-0008]
kind: architecture
decided: 2026-10-16
decision-makers: [Gernot Starke]
consulted: []
informed: []
amends: ["[[DR-031-product-export-via-allow-list-script]]"]
superseded-by: []
---

# The metamodel is explicit, one page per construct in sys42/method/metamodel/

> follows [[MADR]]
>
> Code paths on this page refer to the dashboard app in [systems42-dashboard](https://github.com/systems42-org/systems42-dashboard); meta no longer holds the dashboard code ([#38](https://github.com/systems42-org/systems42/issues/38)).

## Context and Problem Statement

The wiki's metamodel — which content types exist, which fields they carry, which
fields are relations and in which direction, which section each type belongs to,
what the dashboard projects from which fields — was never written down in one
place. It was restated, partially, in `CLAUDE.md`, the template frontmatter
comments, the dashboard's `catalog.py`, dictionaries in `app.py`, the
`req42` anchor, `docs/req42/`, the workflows and the skills — and it drifted:
type lists still named *user story* and *feature* after the one-type decision,
and renaming req42 block 04 touched 34 files.

The metamodel should also be reusable across projects and extensible to arc42,
with the *handling* of meta-information generic and its *content* specific.
Decided in the spawned project isaqb-atrium (its ADR-0008) and harvested here.

## Considered Options

1. Keep the metamodel implicit, spread over its consumers.
2. One machine-readable file (`metamodel.yaml`).
3. One markdown page per construct instance in `sys42/method/metamodel/`, frontmatter
   as the contract, wikilinks between pages (the pattern of `sys42/method/anchors/`).

## Decision Outcome

Chosen option: **3**, because it is both machine-readable (frontmatter) and
readable and linkable in Obsidian, and a new type or relation is one new page.

1. **`sys42/method/metamodel/` is the single statement of the schema.** `CLAUDE.md`
   keeps its one-line-per-type table for the agent's context.
2. **Two levels.** `meta-metamodel.md` defines seven framework-agnostic
   constructs — `type`, `relation`, `framework`, `projection`, `anchor`,
   `altitude-scale`, `rule`. Everything else is an instance: `types/` (14),
   `relations/` (12), `frameworks/` (req42, arc42, commons = 18 sections),
   `projections/` (6), `altitude.md`, `rules/`. Adding arc42 adds instances,
   never constructs. Filenames carry a construct prefix (`type-`, `rel-`, `fw-`,
   `proj-`, `rule-`).
3. **Relations are data**: direction, semantics, stored or projected inverse and
   reciprocity are declared per relation.
4. **The lint is the enforcement.** `sys42/method/scripts/metamodel-lint.py` diffs the
   pages against `_templates/` (field sets must match exactly; every template
   needs a type page), the wiki folders, `sys42/method/anchors/` and the dashboard
   catalog; `tests/test_metamodel_lint.py` runs it with the dashboard tests.
5. **Shipped as a product path**: `new-project.sh` mirrors `sys42/method/metamodel/`
   (amends [[DR-031-product-export-via-allow-list-script|DR-031]]).
6. **Left open on purpose:** the altitude of use cases relative to epics;
   `altitude.md` records it as open, and no rule compares altitude across types.

### Consequences

- Good: the next rename or new type is one page plus its template; the lint names
  every consumer that disagrees.
- Good: the dashboard renders the metamodel at `/metamodel` (graph of types and
  relations grouped by section, tables with definitions, fields and a live
  example per type), read from this folder — no second statement of it.
- Bad: until `catalog.py` and the type/label dictionaries in `app.py` are derived
  from `frameworks/` and `types/`, they are a second statement the lint compares.
- Neutral: templates stay hand-written, they carry the prose the agent writes
  from; prose wikilinks in page bodies stay untyped edges.

### Confirmation

`python3 sys42/method/scripts/metamodel-lint.py` exits 0; the dashboard test suite
includes it.
