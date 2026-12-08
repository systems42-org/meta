---
id: FR-023
type: functional-requirement
title: Requirement stereotypes
status: draft
created: 2026-10-15
updated: 2026-12-08
sources: ["[[SRC-009-additional-requirement-types]]", "[[SRC-012-functional-requirement-level-and-notation]]"]
related: ["[[FR-003-configurable-requirements-hierarchy]]", "[[FR-004-choose-the-hierarchy-vocabulary-per-project]]", "[[FR-019-inherit-the-stereotype-from-the-parent-requirement]]", "[[DT-015-requirements-schema]]", "[[DT-013-requirement-stereotype]]", "[[DT-011-backlog-axis]]", "[[DT-003-capture]]", "[[ISS-019-use-cases-folder-redundant]]", "[[DR-012-functional-requirement-stereotypes]]", "[[STK-002-requirements-engineers]]", "[[STK-005-development-teams]]"]
tags: [functional-requirement]
stereotype: agile
level: feature
parent: []
priority: Should
lane: backbone
order:
goal: ["[[GOAL-002-reliable-specifications-faster]]", "[[GOAL-007-faster-product-delivery-with-ai]]"]
---

# Requirement stereotypes

## Story

As a [[STK-002-requirements-engineers|requirements engineer]] I want **to write
the functional requirements of a project, or of one building block, in the
[[DT-013-requirement-stereotype|requirement stereotype]] that fits them**, so that **flows with
failure paths, single rules and information needs are stated completely, and an
AI agent acting on them has nothing to guess**.

**PROBLEM / GOAL**

Functional requirements are written only as epics and user stories today
([[DR-012-functional-requirement-stereotypes|DR-012]]). Stories work well as
units of planning, but they fit three recurring kinds of requirement badly
([[SRC-009-additional-requirement-types|SRC-009]]):

- **Multi-step interactions with failure paths.** A story states a goal, not
  the flow or what happens when a step fails. Those flows end up scattered over
  acceptance criteria, or go missing.
- **Single rules and properties** ("amounts are stored with two decimal
  places"). Wrapping them in "As a … I want …" adds noise and hides the rule.
- **Information needs.** Reports, dashboards and exports are about content and
  definitions, not behaviour.

For Systems42 this weighs more than usual: AI agents read the requirements and
act on them, and an agent does not ask when something is ambiguous or missing.
It guesses. Each stereotype is chosen to make one kind of gap visible.

**The shipped requirement stereotypes** combine a writing form with its allowed
levels; `level:` records one of those levels on each FR page. The selected
stereotype also defines the available hierarchy vocabulary.

| Stereotype | Levels | Form | Fits |
|---|---|---|---|
| Agile (default) | `epic`, `feature`, `story` | Story format | Planning units for a team |
| Use case | `kite`, `sea`, `fish` | Cockburn-style use case | Multi-step flows with failure paths |
| EARS | `feature`, `requirement` | [[DT-016-ears-requirement|EARS sentence]] | Single functions or rules |
| Prose | `feature`, `requirement` | Prose with acceptance criteria | Rules with exceptions or context |
| Report brief | To be defined | [[DT-017-report-brief|Report brief]] plus [[DT-019-metric-definition|metric definitions]] | Reports, dashboards, exports, KPIs |

An FR stores both `stereotype:` and `level:`. The stereotype's levels are ordered
from coarse to fine; they do not determine the `parent:` graph depth, and a
requirement may skip a level. All functional requirements, including use cases,
remain one type in `wiki/functional-requirements/`. New use-case requirements
use `FR-NNN` IDs and `stereotype: use-case`; existing IDs, if any, remain stable.

The default requirement stereotype is Agile. An explicitly selected stereotype on one FR has
highest priority. Without that explicit choice, a new FR takes its parent's
stereotype, and an FR without a parent takes the project default. If an FR has
parents with different stereotypes, Capture asks which stereotype applies
([[FR-019-inherit-the-stereotype-from-the-parent-requirement|FR-019]]). Where a requirement fits EARS, EARS is
preferred over prose ([[SRC-009-additional-requirement-types|SRC-009]]).

**Common to all stereotypes.** Stable IDs, a rationale, and links to related
items. Agile uses the story's "so that" clause as its rationale; other
stereotypes have a Rationale section ([[SRC-009-additional-requirement-types|SRC-009]]).
Priority, release and order are optional planning fields independent of
stereotype. Missing content is an Inspect finding; Capture remains advisory
(`AGENTS.md`).

`building-blocks:` on an FR records the `concerns` assignment; `drivers:` on a
Building Block records requirements that `drive` that block. These are distinct
relations and may both connect the same pair ([[FR-005-link-a-requirement-to-a-building-block|FR-005]]).

Project-specific requirement stereotypes may be added as custom stereotype files. They survive
`make sync`, are not overwritten or deleted, and are not harvested back into
the product repository ([[DR-038-functional-requirement-notations-and-levels|DR-038]]).

**Success metric(s).** Share of requirements that an implementing agent can act
on without a clarifying question or a wrong guess, measured while Systems42 is
built with itself ([[CON-003-systems42-is-built-with-systems42|CON-003]]). No
baseline or target yet (human, 2026-10-15).

**Scope.** in: shipped and custom requirement stereotypes; per-project defaults and
the parent's stereotype as default; explicit per-FR stereotype; a rationale in every stereotype. · out:
delivery, scheduling, permissions and performance of reports. These stay
behavioural or quality requirements even when their parent uses the report-brief
stereotype ([[FR-027-specify-an-information-need-as-report-brief-and-metric-definitions|FR-027]]).

## Hierarchy

- **Parent:** none. Related to [[FR-003-configurable-requirements-hierarchy|FR-003]],
  which constrains stereotype levels and the requirement parent graph.
- **Children:** [[FR-024-write-requirements-as-cockburn-style-use-cases|FR-024]],
  [[FR-025-write-requirements-as-ears-sentences|FR-025]],
  [[FR-026-write-requirements-in-prose-with-acceptance-criteria|FR-026]],
  [[FR-027-specify-an-information-need-as-report-brief-and-metric-definitions|FR-027]].

> [!note] Open points
> - Priority Should (feature), set by the human during capture, 2026-10-15.
> - The meaning change to the FR type and its metamodel implementation follow
>   draft [[DR-038-functional-requirement-notations-and-levels|DR-038]].
> - Whether Activity Models remain a content type or Activity Diagrams become
>   projections remains open on [[ISS-019-use-cases-folder-redundant|ISS-019]].
> - The relation between metric definitions and glossary terms remains open on
>   [[ISS-020-metric-definition-versus-glossary-term|ISS-020]].
