---
id: STK-005
type: stakeholder
title: Development Teams
status: draft
created: 2026-10-06
updated: 2026-12-01
sources: ["[[SRC-001-stakeholder-initial-version]]", "[[SRC-041-systems42-site-product-users]]"]
related: ["[[DT-001-living-spec]]", "[[STK-011-power-users]]"]
tags: [stakeholder]
aliases: []
role: Development Team
influence: medium
interest: high
provides: ["implementation feedback on whether a story was actually buildable as written"]
receives: ["stories with acceptance criteria", "the current living spec"]
nature: organization
context_role:
---

# Development Teams

**Snapshot.** Build the product from the backlog. Named in
[[SRC-001-stakeholder-initial-version|SRC-001]] as a target user group of
Systems42; modeled here as a team unit (`nature: organization`) rather than an
individual persona.

This includes developers who already build with AI agents, ad hoc as vibe
coders or as agentic coding teams, and lack discipline in requirements and
architecture ([[SRC-041-systems42-site-product-users|SRC-041]]). Vibe coders
with a domain background are [[STK-011-power-users|STK-011]].

**Goals.** > follows [[PAM]]
- Implement from unambiguous, testable stories ([[INVEST]], [[acceptance-criteria]])
  without needing a clarifying meeting for every ticket.
- Trust that the spec they're building against is current — the exact promise
  of a [[DT-001-living-spec|living spec]], not a stale document.

**Concerns / pains.**
- Specs going stale against the code — the anti-pattern the living spec exists
  to prevent; if it fails, the team is back to reverse-engineering intent from
  source code.
- Acceptance criteria that aren't actually testable.

**Interactions.** None captured yet — no direct requirement links are recorded in
this vault yet.

> [!assumption] Goals/concerns above are inferred from the role's standard
> function in req42, not sourced from the raw material (which names the role
> only). Correct or replace as needed.
