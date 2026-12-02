---
id: FR-009
type: functional-requirement
title: Decision records
status: draft
created: 2026-10-13
updated: 2026-11-19
sources: ["[[SRC-007-team-meeting-2026-10-12]]"]
related: ["[[DT-005-decision-record]]", "[[ISS-018-several-adrs-are-requirements-in-disguise]]", "[[DR-001-record-architecture-decisions]]", "[[STK-003-product-owners]]", "[[STK-004-software-system-architects]]", "[[FR-006-architecture-documentation-arc42]]", "[[DR-034-decisions-as-madr-records-in-the-wiki]]", "[[CON-005-ubiquitous-language-is-english]]"]
tags: [functional-requirement]
stereotype: agile
level: feature
parent: []
priority: Should
release: backlog
lane: backbone
order:
goal: ["[[GOAL-002-reliable-specifications-faster]]", "[[GOAL-006-predictable-change-effort]]"]
---

# Decision records

## Story

As a [[STK-003-product-owners|product owner]] or
[[STK-004-software-system-architects|architect]] I want **to record every
decision — architectural or business — in one place, typed by kind**, so that
**nobody has to decide up front which register a decision belongs in, and all
decisions are found together**.

**PROBLEM / GOAL**

Architecture decisions (ADRs) and business decisions are hard to tell apart,
and the distinction is often irrelevant. Keeping them apart has also let
requirements and conventions slip into the ADR log
([[ISS-018-several-adrs-are-requirements-in-disguise|ISS-018]]).

**Success metric(s).** Every decision in a vault is a
[[DT-005-decision-record|decision record]] with a kind; none is filed as an ADR
that would not pass the hardened ADR rule.

**Scope.** in:
- One decision type, kind `architecture | business | undefined` (undefined for
  unclear cases).
- Shown as a section of the dashboard's **Commons** area (C7), replacing the
  Architecture area's A6 *Architecture Decisions*
  (DR-033 (retired, now [systems42-dashboard FR-017](https://github.com/systems42-org/systems42-dashboard/blob/main/wiki/functional-requirements/FR-017-browse-by-area-and-section.md))).
- Review of the existing ADRs: those that are really requirements are turned
  into requirements.
- Hardening of the ADR rule ([[DR-001-record-architecture-decisions|DR-001]]).

· out: IDs for requirements (discussed separately, see
[[ISS-017-id-allocation-across-parallel-branches|ISS-017]]); decisions may keep IDs.

**Acceptance criteria.** > follows [[acceptance-criteria]]
- Given a new decision, when it is recorded, then it carries one kind:
  architecture, business or undefined.
- Given the dashboard, then all decisions appear together in the Commons area,
  filterable by kind; the Architecture area no longer has its own decisions
  section.
- Given the existing records in `_system/adr/`, when this feature ships, then
  each has been reviewed, and those judged requirements or conventions have
  been moved to their proper home
  ([[ISS-018-several-adrs-are-requirements-in-disguise|ISS-018]]).
- Given the feature ships, then the rule for what counts as an architecture
  decision is hardened ([[DR-001-record-architecture-decisions|DR-001]] amended; the "never invent fields without an
  ADR" rule in `CLAUDE.md` replaced) in the same change.

## Hierarchy

- **Parent:** none. **Children:** none yet.

> [!note] Open points
> - Decided at the team meeting of 2026-10-12; priority Should (no priority in
>   the minutes; human confirmed 2026-10-13).
> - The minutes say "Commons/System"; the area keeps its name **Commons**
>   (human, 2026-10-13).
> - Changes the section catalog of DR-033 and the schema — delivered by PR. (DR-033 is retired; its catalog is now described in [systems42-dashboard FR-017](https://github.com/systems42-org/systems42-dashboard/blob/main/wiki/functional-requirements/FR-017-browse-by-area-and-section.md).)
> - **Built 2026-10-17** ([[DR-034-decisions-as-madr-records-in-the-wiki|DR-034]]): `wiki/decisions/` with the [[MADR]]
>   template, Commons section C7 at `/decisions` filterable by kind, A6 removed,
>   every ADR reviewed and re-filed
>   ([[ISS-018-several-adrs-are-requirements-in-disguise|ISS-018]] resolved),
>   the rule hardened in `CLAUDE.md`. Design decisions from the grilling: one
>   register (Systems42's schema decisions are decisions about the specified
>   system); `DR-NNN` with ADR numbers kept 1:1; full MADR with optional
>   `decision-makers` (names), `consulted`, `informed`; decisions do not ship
>   to new projects.
