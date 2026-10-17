---
id: FR-023
type: functional-requirement
title: Requirements schemas
status: draft
created: 2026-10-15
updated: 2026-10-15
sources: ["[[SRC-009-additional-requirement-types]]"]
related: ["[[FR-003-configurable-requirements-hierarchy]]", "[[FR-004-choose-the-hierarchy-vocabulary-per-project]]", "[[FR-019-choose-a-hierarchy-per-building-block]]", "[[GLO-015-requirements-schema]]", "[[GLO-013-requirement-notation]]", "[[GLO-011-backlog-axis]]", "[[GLO-003-capture]]", "[[ISS-019-use-cases-folder-redundant]]", "[[DR-012-functional-requirement-stereotypes]]", "[[STK-002-requirements-engineers]]", "[[STK-005-development-teams]]"]
tags: [functional-requirement]
stereotype: feature
parent: []
priority: Should
release: backlog
lane: backbone
order:
goal: ["[[GOAL-002-reliable-specifications-faster]]", "[[GOAL-007-faster-product-delivery-with-ai]]"]
---

# Requirements schemas

## Story

As a [[STK-002-requirements-engineers|requirements engineer]] I want **to write
the functional requirements of a project, or of one building block, in the
[[GLO-013-requirement-notation|notation]] that fits them**, so that **flows with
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
It guesses. Each notation is chosen to make one kind of gap visible.

**The five [[GLO-015-requirements-schema|requirements schemas]]** (human,
2026-10-15). A schema bundles a hierarchy vocabulary ([[GLO-011-backlog-axis|backlog axis]])
and a notation, so choosing one is the same setting as
[[FR-004-choose-the-hierarchy-vocabulary-per-project|FR-004]]. Usually one
schema holds for the whole project; a building block may choose another
([[FR-019-choose-a-hierarchy-per-building-block|FR-019]]).

| Schema | Notation | Fits | Story |
|---|---|---|---|
| Agile (default) | Epic → (Feature →) user story | Units of planning for a team | exists ([[FR-004-choose-the-hierarchy-vocabulary-per-project\|FR-004]]) |
| Use case | Cockburn-style use case | Multi-step flows with failure paths | [[FR-024-write-requirements-as-cockburn-style-use-cases\|FR-024]] |
| EARS | [[GLO-016-ears-requirement\|EARS sentence]] | Single functions or rules, easy to state | [[FR-025-write-requirements-as-ears-sentences\|FR-025]] |
| Prose | Prose with acceptance criteria | Rules with exceptions, or rules that need context | [[FR-026-write-requirements-in-prose-with-acceptance-criteria\|FR-026]] |
| Data | [[GLO-017-report-brief\|Report brief]] + [[GLO-019-metric-definition\|metric definitions]] | Reports, dashboards, exports, KPIs | [[FR-027-specify-an-information-need-as-report-brief-and-metric-definitions\|FR-027]] |

The source's "which type when" table routed each single requirement. In
Systems42 it guides the choice of schema for a project or building block
instead. Where a requirement fits EARS, EARS is preferred over prose (source).

**Common to all schemas.** Stable IDs, a rationale, and links to related items,
so that requirements can reference each other without duplicating content. In
the agile schema the story's "so that" clause is the rationale; every other
schema's template gets its own rationale (human, 2026-10-15).

**Hierarchy per schema.** Agile: Epic → (Feature →) Story. Use case: Cockburn
[[GLO-009-goal-level|goal levels]] or Use Case → Activity → Subactivity
([[FR-004-choose-the-hierarchy-vocabulary-per-project|FR-004]]). EARS and
prose: **Feature → Requirement** by default (two levels), configurable like any
backlog axis (human, 2026-10-15).

**Mandatory parts are advisory.** Where a schema marks a part as mandatory
(the metric's calculation rule and worked example, the use case's minimal
guarantee), the template marks it as required, capture asks for it, and
Inspect flags a missing one. Nothing blocks (human, 2026-10-15; advisory
enforcement per `CLAUDE.md`).

**Success metric(s).** Share of requirements that an implementing agent can act
on without a clarifying question or a wrong guess, measured while Systems42 is
built with itself ([[CON-003-systems42-is-built-with-systems42|CON-003]]). No
baseline or target yet (human, 2026-10-15).

**Scope.** in: templates and capture support for the four new schemas; a
rationale in every schema; the schema choice per project and per building
block. · out: delivery, scheduling, permissions and performance of reports.
These are written in the project's default schema, and performance as quality
requirements, even when the building block uses the data schema (human,
2026-10-15; [[FR-027-specify-an-information-need-as-report-brief-and-metric-definitions|FR-027]]);
mixing notations requirement by requirement inside one schema.

## Hierarchy

- **Parent:** none. Sibling of [[FR-003-configurable-requirements-hierarchy|FR-003]],
  whose hierarchy vocabulary a schema contains.
- **Children:** [[FR-024-write-requirements-as-cockburn-style-use-cases|FR-024]],
  [[FR-025-write-requirements-as-ears-sentences|FR-025]],
  [[FR-026-write-requirements-in-prose-with-acceptance-criteria|FR-026]],
  [[FR-027-specify-an-information-need-as-report-brief-and-metric-definitions|FR-027]].

> [!note] Open points
> - Priority Should (feature), set by the human during capture, 2026-10-15.
> - Parked schema follow-up (human, 2026-10-15: "backlog now, schema later"):
>   per-schema templates, a rationale field outside the agile schema, EARS and
>   Cockburn use-case anchors in `_system/anchors/`, and the `CLAUDE.md` type
>   table. All of this is delivered by PR once built, together with FR-003's
>   supersession of [[DR-012-functional-requirement-stereotypes|DR-012]].
> - Whether the use-case schema writes `UC-` pages or FR pages in use-case
>   notation depends on [[ISS-019-use-cases-folder-redundant|ISS-019]].
