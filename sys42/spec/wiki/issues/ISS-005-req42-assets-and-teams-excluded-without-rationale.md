---
id: ISS-005
type: issue
title: Why are req42 sections 09 Assets and 10 Teams out of scope?
status: resolved
created: 2026-10-07
updated: 2026-12-09
sources: ["[[SRC-003-assets-and-team]]"]
related: ["[[ISS-004-term-asset-is-ambiguous]]", "[[STK-008-founders-and-maintainers]]", "[[req42]]"]
tags: [issue]
severity: major
kind: gap
raised-by: "[[STK-008-founders-and-maintainers]]"
resolved: 2026-12-09
---

# Why are req42 sections 09 Assets and 10 Teams out of scope?

**What's unresolved.** The wiki declares req42 sections **09 Assets**, **10 Teams**
(and **11 Roadmaps**) out of scope, but no decision record says why. The human disagrees
that Assets and Teams should be excluded (2026-10-07) and deferred the decision.

**Affects.** The req42 coverage of this wiki; [[SRC-003-assets-and-team|SRC-003]]
("Assets & Team" — currently captured only as context on
[[STK-008-founders-and-maintainers|STK-008]] and
[[GOAL-001-systems42-vision|GOAL-001]]); the req42 "Clean Start" group
(01 Goals · 09 Assets · 02 Stakeholders · 03 Scope), of which only 09 is missing.

**Context / evidence.**
- `_system/anchors/req42.md` mapping table: "09 Assets | *out of scope* — project
  resourcing", "10 Teams | *out of scope* — org/team setup"; prose: "project-management
  concerns we deliberately don't capture".
- the former `docs/req42/README.md` (removed with [meta#65](https://github.com/systems42-org/systems42/issues/65)): "does **not** model the project-management blocks
  (09 Assets, 10 Teams, 11 Roadmaps)".
- Introduced with the initial commit; [[DR-007-req42-as-umbrella-anchor|DR-007]] (req42 as umbrella anchor) maps the
  blocks but gives no rationale for the cut — contrary to [[DR-001-record-architecture-decisions|DR-001]] (structural
  decisions are ADRs).
- req42 itself calls Assets "a substantial constraint" on the Product Owner's work
  (<https://github.com/Hruschka/req42-framework>).

**Options.**
1. New content type(s) for Assets and/or Teams — full req42 coverage; schema cost (template, folder, dashboard).
2. Fold Assets into Constraints (`category: organizational|economic`) and Teams into Stakeholders — no new type; may blur meanings.
3. Keep them out of scope, but record the rationale in a decision record — status quo, made explicit.

Whichever is chosen needs a decision record and an update of the req42 anchor.
Related: the meaning of "asset" itself — [[ISS-004-term-asset-is-ambiguous|ISS-004]].

**Resolution.**
Decided by the human on 2026-12-01, a variant of option 1: blocks 09 and
10 come into scope as **one** type, `resource`, in section R4 Resources &
Team(s). R4 says what the project can afford and when: budget, time,
infrastructure and teams side by side. A team is a resource page and links its
members to stakeholders where they are stakeholders. Stakeholders get no team
hierarchy ([meta#103](https://github.com/systems42-org/systems42/issues/103) closed). Fields: `kind`, `amount`, `unit`,
`available`, `members`. A resource is something given that the project uses
up. A constraint narrows the choice of solutions, so a fixed deadline is a
resource. On 2026-12-02 the human confirmed this against req42's
[Tip A-1-02](https://docs.req42.de/tips/A-1-2/) ("Deadlines and budget limits
are not goals, but constraints"): the tip separates goals from everything
else and does not place deadlines in section 07. The `resource` type page
names the tip and this reading. Roadmap elements (R5) link the resources they draw on with
`uses:` ([meta#104](https://github.com/systems42-org/systems42/issues/104)). Block 11 Roadmaps follows in [meta#104](https://github.com/systems42-org/systems42/issues/104). The human
chose no decision record: the issue text in [meta#100](https://github.com/systems42-org/systems42/issues/100) carries the
choice. The change was merged in [meta#187](https://github.com/systems42-org/systems42/pull/187).
