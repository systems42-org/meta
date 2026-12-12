---
id: STK-009
type: stakeholder
title: Workshop facilitator
status: draft
created: 2026-10-13
updated: 2026-11-19
sources: ["[[SRC-007-team-meeting-2026-10-12]]"]
related: ["[[STK-001-business-analysts]]", "[[STK-002-requirements-engineers]]", "[[FR-010-requirements-dashboard]]"]
tags: [stakeholder]
aliases: ["facilitator"]
role: Runs a requirements workshop with the Systems42 dashboard
influence: medium
interest: high
provides: ["dashboard display settings (which areas and sections are shown)"]
receives: []
nature: person
context-role:
---

# Workshop facilitator

**Snapshot.** The person who runs a requirements workshop with Systems42 and
drives the shared dashboard for the group. A role, not a separate person: it is
often the same person as a [[STK-001-business-analysts|business analyst]], a
[[STK-002-requirements-engineers|requirements engineer]] or another participant
(human, 2026-10-13, during the capture of
[[SRC-007-team-meeting-2026-10-12|SRC-007]]). The dashboard already
distinguishes this role: only the facilitator may open the Configure dialog
([the View of the dashboard](https://github.com/systems42-org/systems42-dashboard/blob/main/sys42/spec/wiki/functional-requirements/FR-046-shared-session-in-a-workshop.md)).

**Goals.**
- Show the group only what the workshop needs, so discussion stays on topic.

**Concerns / pains.**
- Sections a small project does not use clutter the shared view.

**Interactions.** the View of the dashboard ([systems42-dashboard FR-046](https://github.com/systems42-org/systems42-dashboard/blob/main/sys42/spec/wiki/functional-requirements/FR-046-shared-session-in-a-workshop.md));
the dashboard as a whole, [[FR-010-requirements-dashboard|FR-010]].
