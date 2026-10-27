---
id: GLO-019
type: glossary-term
title: Metric definition
status: draft
created: 2026-10-15
updated: 2026-10-27
sources: ["[[SRC-009-additional-requirement-types]]", "[[SRC-012-functional-requirement-level-and-notation]]"]
related: ["[[GLO-017-report-brief]]", "[[GLO-013-requirement-notation]]", "[[GLO-015-requirements-schema]]", "[[FR-027-specify-an-information-need-as-report-brief-and-metric-definitions]]", "[[ISS-020-metric-definition-versus-glossary-term]]"]
tags: [glossary]
aliases: [KPI definition, figure definition]
bounded-context: Systems42 method
agreed: false
stereotype:
---

# Metric definition

**Definition.** The requirement that fixes what one figure in a report means and how it is computed, precisely enough that a query and a test can be written from it.

**In context.** Part of the [[GLO-013-requirement-notation|requirement notation]] ([[FR-027-specify-an-information-need-as-report-brief-and-metric-definitions|FR-027]]). A metric definition has a name, a business definition, a calculation rule (including what is excluded), unit, rounding and time reference, data sources and owner, an aggregation rule (sum, average, distinct count; not every metric can be added up across dimensions), known data-quality limits, and a worked example with concrete numbers. The source makes the calculation rule and the worked example mandatory, because they translate directly into tests. Most reporting disputes come from one figure being read two ways, e.g. "revenue" by booking date or by delivery date, with or without cancellations.

**Distinguish from.** [[GLO-017-report-brief|Report brief]]: which metrics a report shows, for whom and why. A glossary term of the same name: how the two relate is open ([[ISS-020-metric-definition-versus-glossary-term|ISS-020]]).
