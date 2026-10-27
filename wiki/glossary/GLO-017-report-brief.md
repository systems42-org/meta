---
id: GLO-017
type: glossary-term
title: Report brief
status: draft
created: 2026-10-15
updated: 2026-10-27
sources: ["[[SRC-009-additional-requirement-types]]", "[[SRC-012-functional-requirement-level-and-notation]]"]
related: ["[[GLO-019-metric-definition]]", "[[GLO-013-requirement-notation]]", "[[GLO-015-requirements-schema]]", "[[FR-027-specify-an-information-need-as-report-brief-and-metric-definitions]]"]
tags: [glossary]
aliases: [information need]
bounded-context: Systems42 method
agreed: false
stereotype:
---

# Report brief

**Definition.** The requirement that describes an information need (a report, dashboard, data export or KPI view) by its purpose, audience and content, rather than by behaviour.

**In context.** Part of the [[GLO-013-requirement-notation|requirement notation]] ([[FR-027-specify-an-information-need-as-report-brief-and-metric-definitions|FR-027]]). A brief states the decision or action the report supports, the audience, the guiding questions, the included metrics, dimensions and filters with granularity, data freshness and frequency, format, access rights and an acceptance criterion. Every metric it includes is defined once in a [[GLO-019-metric-definition|metric definition]].

**Distinguish from.** [[GLO-019-metric-definition|Metric definition]]: what one figure means and how it is calculated. Delivery, scheduling, permissions and performance of a report are behavioural or quality requirements, not part of the brief.
