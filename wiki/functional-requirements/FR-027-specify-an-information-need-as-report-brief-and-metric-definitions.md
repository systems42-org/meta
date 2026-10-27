---
id: FR-027
type: functional-requirement
title: Specify an information need as report brief and metric definitions
status: draft
created: 2026-10-15
updated: 2026-10-27
sources: ["[[SRC-009-additional-requirement-types]]", "[[SRC-012-functional-requirement-level-and-notation]]"]
related: ["[[GLO-017-report-brief]]", "[[GLO-019-metric-definition]]", "[[GLO-013-requirement-notation]]", "[[FR-019-choose-a-hierarchy-per-building-block]]", "[[ISS-020-metric-definition-versus-glossary-term]]", "[[STK-001-business-analysts]]", "[[STK-002-requirements-engineers]]"]
tags: [functional-requirement]
notation: agile
level: story
parent: ["[[FR-023-requirements-schemas]]"]
priority: Could
release: backlog
lane: backbone
order:
goal: ["[[GOAL-002-reliable-specifications-faster]]", "[[GOAL-007-faster-product-delivery-with-ai]]"]
---

# Specify an information need as report brief and metric definitions

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-001-business-analysts|business analyst]] I want **to use the
report-brief notation, so that reports, dashboards, exports and KPIs are captured as a
[[GLO-017-report-brief|report brief]] plus one
[[GLO-019-metric-definition|metric definition]] per figure**, so that **every
figure has one meaning, and an agent can write a correct query and test from it**.

**Acceptance criteria.** > follows [[acceptance-criteria]]
- Given a project or building block on the report-brief notation, when a source describes
  a report, dashboard, export or KPI, then capture writes a report brief with:
  purpose (the decision or action it supports), audience, guiding questions,
  included metrics, dimensions and filters with granularity, data freshness and
  frequency, format, access rights, and an acceptance criterion.
- Given a report brief that includes a metric, then the metric links to exactly
  one metric definition with: name, business definition, calculation rule
  (including exclusions), unit, rounding and time reference, data sources and
  owner, aggregation rule, known data-quality limits, and a worked example with
  concrete numbers.
- Given a metric definition without a calculation rule or without a worked
  example, then capture asks for the missing part and Inspect flags it; both
  are mandatory, enforced advisorily ([[FR-023-requirements-schemas|FR-023]]).
- Given "revenue per region" defined by booking date and also by delivery date,
  then two distinct metric definitions exist, or the contradiction is raised as
  an Issue. Never one silently merged figure.
- Given a report brief or metric definition, then it carries a stable ID, a
  rationale and links to related items ([[FR-023-requirements-schemas|FR-023]]).

## Hierarchy

- **Parent:** [[FR-023-requirements-schemas|FR-023]].

> [!note] Open points
> - Delivery, scheduling, permissions and performance of reports are not part
>   of the brief. They stay behavioural or quality requirements
>   ([[SRC-009-additional-requirement-types|SRC-009]]), written in the
>   project's default notation even when the building block uses the report-brief notation
>   (human, 2026-10-15).
> - The report-brief notation is typically chosen for one building block, e.g.
>   "Reporting"; this gives [[FR-019-choose-a-hierarchy-per-building-block|FR-019]]
>   the structuring approach it was missing. Priority Could, like FR-019 (human,
>   2026-10-15).
> - How a metric definition relates to a glossary term of the same name is open
>   ([[ISS-020-metric-definition-versus-glossary-term|ISS-020]]).
