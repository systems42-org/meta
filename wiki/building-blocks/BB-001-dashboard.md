---
id: BB-001
type: building-block
title: Dashboard
status: draft
created: 2026-10-28
updated: 2026-11-19
sources: ["[[SRC-014-dashboard-building-block]]", "[[SRC-007-team-meeting-2026-10-12]]", "[[SRC-015-dashboard-scope-and-traceability-review]]", "[[SRC-036-dashboard-requirements-one-home]]"]
related: ["[[DT-006-building-block]]", "[[DT-007-building-block-level]]", "[[DT-010-scope-building-block]]"]
tags: [building-block]
parent: "[[CTX-001-systems42-scope]]"
drivers: ["[[FR-010-requirements-dashboard]]"]
decisions: []
uses: []
location: https://github.com/systems42-org/systems42-dashboard
---

# Dashboard

> follows [[arc42]] (section 5, black box)

## Purpose / Responsibility

Present a readable, browsable view of the Systems42 specification for people
without Obsidian ([[FR-010-requirements-dashboard]]). The dashboard's own
requirements, quality requirements and decisions are in the
[systems42-dashboard](https://github.com/systems42-org/systems42-dashboard/tree/main/wiki) repository, not here.

The Dashboard sits directly within [[CTX-001-systems42-scope]], as a top-level
block in the Building Block View. No enclosing Systems42 building-block page
is required.

No block code is assigned in this capture. Block-scoped numbering remains
separate work under [[FR-020-block-scoped-requirement-ids]]; the linked
requirements retain their existing IDs.

## Location

The Dashboard's code, tests and implementation decisions live in the
[systems42-dashboard](https://github.com/systems42-org/systems42-dashboard)
repository. meta runs its published image, at the release pinned as
`dashboard_version` in `_system/wiki.yaml`.

## Interfaces

- Offers [[STK-007-subject-matter-experts|reviewers]] browser views of the
  specification and its requirement hierarchy.
- Lets the [[STK-009-workshop-facilitator|workshop facilitator]] choose which
  areas and sections are visible; readers control their own presentation of
  cross-references and metadata.
- Requirement content is maintained in the wiki, outside the Dashboard
  ([[FR-010-requirements-dashboard]]).

The `building-blocks:` assignment on the feature says it concerns this block.
The block's `drivers:` names [[FR-010-requirements-dashboard]] as the feature
it exists to answer. These links do not establish a verified delivery state.
