---
id: FR-009
type: functional-requirement
title: Record decisions in one place
aliases: ["Decision records"]
status: draft
created: 2026-10-13
updated: 2026-12-04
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

# Record decisions in one place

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
[[DT-005-decision-record|decision record]] with a kind; none is filed that fails
the rule for what counts as a decision.

**Scope.** in:
- One decision type, kind `architecture | business | undefined` (undefined for
  unclear cases).
- All decisions are found in one place, whatever their kind.
- A rule for what counts as a decision.

· out: IDs for requirements (settled separately, see
[[ISS-017-id-allocation-across-parallel-branches|ISS-017]]); decisions keep IDs.

**Acceptance criteria.** > follows [[acceptance-criteria]]
- Given a new decision, when it is recorded, then it carries one kind:
  architecture, business or undefined.
- Given the recorded decisions, then all of them are listed together and can
  be filtered by kind.
- Given a choice that is not cross-cutting, not expensive to reverse, or not a
  real choice among named alternatives, then it is not recorded as a decision
  record. A standing rule or a wanted capability becomes a requirement
  ([[DR-034-decisions-as-madr-records-in-the-wiki|DR-034]]).

## Hierarchy

- **Parent:** none. **Children:** none yet.
