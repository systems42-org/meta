---
id: FR-044
type: functional-requirement
title: Record project resources and teams
status: draft
created: 2026-12-06
updated: 2026-12-06
sources: ["[[SRC-044-resources-teams-in-systems42]]", "[[SRC-003-assets-and-team]]", "[[SRC-045-requirements-documentation-req42]]"]
related: ["[[ISS-004-term-asset-is-ambiguous]]", "[[ISS-005-req42-assets-and-teams-excluded-without-rationale]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-045-requirements-documentation-req42]]"]
building-blocks: ["[[BB-002-metamodel]]"]
priority: Must
release: backlog
lane: backbone
order:
goal: []
delivery: implemented
delivery-checked: 2026-12-06T16:18:05+01:00
---

# Record project resources and teams

## Story

As a [[STK-003-product-owners|product owner]], I want **to record the resources available to my project** so I can plan within its budget, time, infrastructure, and team capacity.

**Acceptance criteria.** > follows [[acceptance-criteria]]

- Given an available resource, when Capture records it, then R4 (Resources & Teams) holds one `resource` page with a kind of budget, time, team, infrastructure, or other.
- Given an approved budget of 120,000 EUR for the first half of the year, when Capture records it, then the page records the amount, unit, and period. When a resource quantity is known, the amount and unit are recorded together.
- Given a fixed project deadline, when Capture records it, then it can save a time resource with just an end date.
- Given a team with stated capacity and availability, when Capture records it, then the team page can hold both and link to existing stakeholder pages for team members who are stakeholders.
- Given the funding described in [[SRC-003-assets-and-team|Assets & Team]], when Capture records it, then the resource page describes the funding in prose and leaves the amount and period unspecified.

## Hierarchy

- **Parent:** [[FR-045-requirements-documentation-req42|Requirements documentation (req42)]]. The [[SRC-044-resources-teams-in-systems42#Closing round|closing round]] records the priority and scope of this story.

The [dashboard requirement](https://github.com/systems42-org/systems42-dashboard/blob/main/wiki/functional-requirements/FR-044-sections-come-from-the-repositorys-metamodel.md) covers browsing the resource pages.
