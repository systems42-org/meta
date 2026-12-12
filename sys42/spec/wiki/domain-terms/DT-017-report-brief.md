---
id: DT-017
type: domain-term
title: Report brief
status: draft
created: 2026-10-15
updated: 2026-12-08
sources:
- '[[SRC-009-additional-requirement-types]]'
- '[[SRC-012-functional-requirement-level-and-notation]]'
related:
- '[[DT-019-metric-definition]]'
- '[[DT-013-requirement-stereotype]]'
- '[[DT-015-requirements-schema]]'
- '[[FR-027-specify-an-information-need-as-report-brief-and-metric-definitions]]'
tags:
- domain-term
aliases:
- information need
- GLO-017
- GLO-017-report-brief
bounded-context: Systems42 method
agreed: false
stereotype: null
---

# Report brief

**Definition.** The requirement that describes an information need (a report, dashboard, data export or KPI view) by its purpose, audience and content, rather than by behaviour.

**In context.** Part of the [[DT-013-requirement-stereotype|requirement stereotype]] ([[FR-027-specify-an-information-need-as-report-brief-and-metric-definitions|FR-027]]). A brief states the decision or action the report supports, the audience, the guiding questions, the included metrics, dimensions and filters with granularity, data freshness and frequency, format, access rights and an acceptance criterion. Every metric it includes is defined once in a [[DT-019-metric-definition|metric definition]].

**Distinguish from.** [[DT-019-metric-definition|Metric definition]]: what one figure means and how it is calculated. Delivery, scheduling, permissions and performance of a report are behavioural or quality requirements, not part of the brief.
