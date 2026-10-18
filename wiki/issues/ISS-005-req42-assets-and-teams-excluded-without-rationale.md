---
id: ISS-005
type: issue
title: Why are req42 sections 09 Assets and 10 Teams out of scope?
status: open
created: 2026-10-07
updated: 2026-10-13
sources: ["[[SRC-003-assets-and-team]]"]
related: ["[[ISS-004-term-asset-is-ambiguous]]", "[[STK-008-founders-and-maintainers]]", "[[req42]]"]
tags: [issue]
severity: major
kind: gap
raised-by: "[[STK-008-founders-and-maintainers]]"
resolved: null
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
- `docs/req42/README.md`: "does **not** model the project-management blocks
  (09 Assets, 10 Teams, 11 Roadmaps)".
- Introduced with the initial commit; [[DR-007-req42-as-umbrella-anchor|DR-007]] (req42 as umbrella anchor) maps the
  blocks but gives no rationale for the cut — contrary to [[DR-001-record-architecture-decisions|DR-001]] (structural
  decisions are ADRs).
- req42 itself calls Assets "a substantial constraint" on the Product Owner's work
  (`docs/req42/req42-framework-DE.md`).

**Options.**
1. New content type(s) for Assets and/or Teams — full req42 coverage; schema cost (template, folder, dashboard).
2. Fold Assets into Constraints (`category: organizational|economic`) and Teams into Stakeholders — no new type; may blur meanings.
3. Keep them out of scope, but record the rationale in a decision record — status quo, made explicit.

Whichever is chosen needs a decision record and an update of the req42 anchor and `docs/req42/`.
Related: the meaning of "asset" itself — [[ISS-004-term-asset-is-ambiguous|ISS-004]].

**Resolution.**
