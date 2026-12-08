---
id: DT-019
type: domain-term
title: Metric definition
status: draft
created: 2026-10-15
updated: 2026-12-08
sources:
- '[[SRC-009-additional-requirement-types]]'
- '[[SRC-012-functional-requirement-level-and-notation]]'
related:
- '[[DT-017-report-brief]]'
- '[[DT-013-requirement-stereotype]]'
- '[[DT-015-requirements-schema]]'
- '[[FR-027-specify-an-information-need-as-report-brief-and-metric-definitions]]'
- '[[ISS-020-metric-definition-versus-glossary-term]]'
tags:
- domain-term
aliases:
- KPI definition
- figure definition
- GLO-019
- GLO-019-metric-definition
bounded-context: Systems42 method
agreed: false
stereotype: null
---

# Metric definition

**Definition.** The requirement that fixes what one figure in a report means and how it is computed, precisely enough that a query and a test can be written from it.

**In context.** Part of the [[DT-013-requirement-stereotype|requirement stereotype]] ([[FR-027-specify-an-information-need-as-report-brief-and-metric-definitions|FR-027]]). A metric definition has a name, a business definition, a calculation rule (including what is excluded), unit, rounding and time reference, data sources and owner, an aggregation rule (sum, average, distinct count; not every metric can be added up across dimensions), known data-quality limits, and a worked example with concrete numbers. The source makes the calculation rule and the worked example mandatory, because they translate directly into tests. Most reporting disputes come from one figure being read two ways, e.g. "revenue" by booking date or by delivery date, with or without cancellations.

**Distinguish from.** [[DT-017-report-brief|Report brief]]: which metrics a report shows, for whom and why. A glossary term of the same name: there is none besides the metric, because a metric is itself a domain term with `stereotype: metric` ([[ISS-020-metric-definition-versus-glossary-term|ISS-020]]).
