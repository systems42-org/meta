---
id: DR-038
type: decision-record
title: Model functional requirements through notation-specific levels
status: accepted
created: 2026-10-27
updated: 2026-12-03
sources: ["[[SRC-012-functional-requirement-level-and-notation]]", "[[SRC-014-dashboard-building-block]]", "[[SRC-015-dashboard-scope-and-traceability-review]]"]
related: ["[[FR-003-configurable-requirements-hierarchy]]", "[[FR-005-link-a-requirement-to-a-building-block]]", "[[FR-023-requirements-schemas]]", "[[DT-013-requirement-stereotype]]", "[[ISS-019-use-cases-folder-redundant]]"]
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

## Considered Options

1. Keep the fixed FR stereotypes and a separate use-case type.
2. Use one FR type but keep a single hierarchy vocabulary separate from writing forms.
3. Use one FR type with notation-specific levels and body templates; store both `notation:` and `level:` on each requirement.

## Decision Outcome

Chosen option: **one functional-requirement type with notation-specific levels**. Each FR records its `notation:` and one of that notation's `level:` values. A requirement's level is stored, not derived from the `parent:` graph, which stays a graph and can skip levels. One notation file defines the levels, extra fields, anchors and page body; there is no separate template copy.

Use cases become the `use-case` notation of this type, with the levels `kite`, `sea` and `fish`. The `altitude-scale` construct is removed. The canonical term is **requirement notation**; **requirements schema** is a synonym.

**Whole-system use-case scope (review refinement, 2026-10-28).** The
`scope-building-block:` field names exactly one building block, or the existing
context for a whole-system use case. The alternative was to require an
additional whole-system building-block page solely as a scope target. Reusing
the context keeps one system boundary and supports the chosen direct placement
of [[BB-001-dashboard|Dashboard]] under [[CTX-001-systems42-scope]]. Component
use cases still scope to a building block; the `building-blocks:` assignment
continues to target building blocks only.

**Amendment (2026-10-29): Agile features and stories under a use case.**
*Context.* Syncing this PR into isaqb-atrium showed that its DR-011 (amended
2026-10-19) lets a feature or story name a use case as `parent:`, for special
cases of one use case's alternate flow. Under this decision as first
implemented, those pages became orphans in the Agile projection, and the use
case lost its "Realized by" view.
*Options.* (1) Allow the cross-notation edge: an Agile feature or story may
name a use case at level `sea` or `fish`. (2) Keep `parent:` within one
notation and link such stories through `related:` only. (3) Require an
artificial feature that repeats the use case.
*Decision.* Option 1. An epic never names a use case, and a kite-level use case
takes no Agile children, so the use-case/epic granularity question stays open.
The use case appears as a root beside the epics in the Agile projection, its
page lists what realizes it (projected, never stored), and a feature under it
with `goal: []` serves the use case's goals rather than counting as an enabler.
The preferred way to slice a use case remains its own flows (main success
scenario, extensions); the edge is permitted, not recommended. Decided by
Peter Gerstbach in a review session on 2026-10-29; no source note in `raw/`.

**Amendment (2026-12-08): mixing stereotypes is allowed.** The restriction
"an epic never names a use case, and a kite-level use case takes no Agile
children" is lifted. Any functional requirement may name a parent with
another stereotype. It is unusual, and nothing enforces it either way. The
only hard rule is within the use-case stereotype: a use case sits strictly
below each use-case parent and may skip a level
([[FR-019-inherit-the-stereotype-from-the-parent-requirement|FR-019]]).
Decided by Peter Gerstbach on 2026-12-08, after a design review of the FR-019
plan; no source note in `raw/`.

Rules that follow from this are requirements, not part of this decision: the choice of notation per project, building block and requirement and the custom notation files in [[FR-023-requirements-schemas|FR-023]] and [[FR-019-inherit-the-stereotype-from-the-parent-requirement|FR-019]], the levels per project in [[FR-003-configurable-requirements-hierarchy|FR-003]] and [[FR-004-choose-the-hierarchy-vocabulary-per-project|FR-004]], and the assignment of requirements to building blocks (`concerns`) next to the building blocks' `drivers:` in [[FR-005-link-a-requirement-to-a-building-block|FR-005]].

### Consequences

- Good: Use cases join the FR type and all notations participate in the same FR projections.
- Good: each notation may define levels and sections that fit its writing form.
- Good: a project may refine a use case with Agile features and stories; the dashboard places them under it (amendment 2026-10-29).
- Bad: the FR type, templates, metamodel readers, lint and projections require coordinated implementation and migration.
- Open: whether Activity Models remain stored or Activity Diagrams become projections stays on [[ISS-019-use-cases-folder-redundant|ISS-019]].

## Implementation status

Implemented with PR #29, merged on 2026-10-29. [[DR-044-types-and-stereotypes-hold-the-rules-templates-hold-only-the-page|DR-044]] later made the notations stereotypes of the functional requirement (`stereotype:` instead of `notation:`, files in `_system/metamodel/stereotypes/`); the text below describes the state before it. Functional requirements carry `notation:` and notation-specific `level:`, and the existing FR pages were migrated. Use cases are the `use-case` notation, and the `altitude-scale` construct and the separate use-case type and template are gone. Each notation is one file in `_system/metamodel/notations/` (a project's own in `_system/notations/`) that is both definition and page template. The metamodel lint and the dashboard read these files, and `new-project.sh migrate-requirements` upgrades older projects. Not implemented yet: building-block notation defaults ([[FR-019-inherit-the-stereotype-from-the-parent-requirement|FR-019]]) and the report-brief notation ([[FR-027-specify-an-information-need-as-report-brief-and-metric-definitions|FR-027]]).

## More Information

The source records that this proposal was to be discussed with Peter Hruschka and Gernot Starke. That consultation is not recorded here. This draft captures the choices confirmed during the Capture grilling; the unresolved Activity Model question remains open on [[ISS-019-use-cases-folder-redundant|ISS-019]].
