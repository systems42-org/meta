---
id: FR-003
type: functional-requirement
title: Configurable requirements hierarchy
status: draft
created: 2026-10-13
updated: 2026-10-24
sources: ["[[SRC-007-team-meeting-2026-10-12]]", "[[SRC-008-backlog-structuring-requirements]]", "[[SRC-009-additional-requirement-types]]"]
related: ["[[DR-012-functional-requirement-stereotypes]]", "[[FR-006-architecture-documentation-arc42]]", "[[STK-002-requirements-engineers]]", "[[STK-003-product-owners]]", "[[ISS-017-id-allocation-across-parallel-branches]]", "[[CON-004-architecture-documented-with-arc42]]", "[[GLO-011-backlog-axis]]", "[[ISS-019-use-cases-folder-redundant]]", "[[FR-020-block-scoped-requirement-ids]]", "[[FR-022-hierarchical-sub-indexes]]", "[[FR-023-requirements-schemas]]", "[[GLO-015-requirements-schema]]"]
tags: [functional-requirement]
stereotype: feature
parent: []
priority: Must
release: backlog
lane: backbone
order:
goal: ["[[GOAL-002-reliable-specifications-faster]]", "[[GOAL-005-fast-adoption]]"]
---

# Configurable requirements hierarchy

## Story

As a [[STK-002-requirements-engineers|requirements engineer]] I want **to
structure the requirements of a project as a hierarchy of two to four levels,
named in the vocabulary my team already uses**, so that **the spec reads in the
team's own terms and every level can be tied to the architecture**.

**PROBLEM / GOAL**

Today the backlog has one fixed hierarchy, `epic | feature | story`
([[DR-012-functional-requirement-stereotypes|DR-012]]). Teams decompose
requirements differently: Epic → Feature → Story (agile, Jira-style),
Use Case → Activity → Subactivity, Bounded Context → …, or terms of their own
(e.g. for iSAQB curriculum requirements). Forcing one vocabulary costs adoption
and pushes teams to translate.

**Refinement from [[SRC-008-backlog-structuring-requirements|SRC-008]]** (human-confirmed 2026-10-13).
- The chosen hierarchy is the project's [[GLO-011-backlog-axis|backlog axis]]: **2–4 levels, default 3, Epic → Feature → Story** (req42 section 04), so existing FR pages need no migration.
- Preset vocabularies include **Cockburn [[GLO-009-goal-level|goal levels]]** (cloud, kite, sea, fish, clam — every level a use case) and **Use Case → Activity → Subactivity** (the use case refined by the steps of its flow). What an "Activity" level is — a requirement page or a node of an activity model — is open on [[ISS-019-use-cases-folder-redundant|ISS-019]].
- Items on another vocabulary stay available and linked ("realized by"); the setting decides which hierarchy the backlog and story map project along.
- A separate business-process layer (e.g. ARIS-style) was considered and **rejected** as unnecessary complexity: cloud/kite-level use cases cover business processes.
- Prerequisite: an arc42 building block view ([[CON-004-architecture-documented-with-arc42|CON-004]], [[FR-007-record-the-level-1-building-block-view|FR-007]]).

**Success metric(s).** A project can switch its hierarchy vocabulary and level
count by configuration alone, without editing templates or renaming pages.

**Scope.** in: a hierarchy of 2–4 levels; per-project (per-instance) choice of
level names; linking any level to an architecture building block; adjusting the
levels later. · out: an arc42 building block as a decomposition axis of its own
(it is a link target, see [[FR-005-link-a-requirement-to-a-building-block|FR-005]]).

## Hierarchy

- **Parent:** none.
- **Children:** [[FR-004-choose-the-hierarchy-vocabulary-per-project|FR-004]],
  [[FR-005-link-a-requirement-to-a-building-block|FR-005]],
  [[FR-019-choose-a-hierarchy-per-building-block|FR-019]].
- **Related features** from the same source: [[FR-020-block-scoped-requirement-ids|FR-020]]
  (IDs per building block), [[FR-022-hierarchical-sub-indexes|FR-022]] (sub-indexes).
- **Sibling:** [[FR-023-requirements-schemas|FR-023]] (requirements schemas,
  [[SRC-009-additional-requirement-types|SRC-009]]). The hierarchy vocabulary is
  one half of a [[GLO-015-requirements-schema|requirements schema]]; the
  notation is the other (human, 2026-10-15).

> [!note] Relation to req42
> req42 section 04 structures the backlog as Epics → Features → User Stories; that stays the default. The [[req42]] anchor's mapping lists use cases under section 05 (Supporting Models). The human's reading (2026-10-13): a use case **is** a functional requirement (section 04); only a use-case *diagram* is a supporting model (section 05). Whether `wiki/use-cases/` stays a separate type is open — [[ISS-019-use-cases-folder-redundant|ISS-019]].

> [!note] Open points
> - Decided at the team meeting of 2026-10-12, priority Must confirmed by the
>   human during capture (2026-10-13).
> - Implementing it supersedes the fixed stereotype of
>   [[DR-012-functional-requirement-stereotypes|DR-012]] and changes the
>   functional-requirement template — a schema change, delivered by PR.
> - Refined by [[SRC-008-backlog-structuring-requirements|SRC-008]] (2026-10-13):
>   presets, 2–4 levels, rejected business-process layer, one scope building
>   block per use case ([[FR-005-link-a-requirement-to-a-building-block|FR-005]]).
> - Schema follow-ups, after [[ISS-017-id-allocation-across-parallel-branches|ISS-017]]
>   and [[ISS-019-use-cases-folder-redundant|ISS-019]] are decided (human,
>   2026-10-13): supersede [[DR-012-functional-requirement-stereotypes|DR-012]]; goal levels in the use-case template;
>   `aliases:` on FR/UC templates; ID and index rules in `AGENTS.md`; the req42
>   mapping table. The wording change "building blocks" → [[GLO-008-req42-section|req42 sections]]
>   was done on 2026-10-13 in its own PR.
> - The same meeting floated "no IDs for requirements, tree structure instead".
>   That is an idea under discussion, not a decision — recorded on
>   [[ISS-017-id-allocation-across-parallel-branches|ISS-017]].
