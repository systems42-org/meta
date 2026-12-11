---
id: ISS-020
type: issue
title: How does a metric definition relate to a glossary term of the same name?
status: resolved
created: 2026-10-15
updated: 2026-12-02
sources: ["[[SRC-009-additional-requirement-types]]", "[[SRC-012-functional-requirement-level-and-notation]]"]
related: ["[[DT-019-metric-definition]]", "[[DT-017-report-brief]]", "[[FR-027-specify-an-information-need-as-report-brief-and-metric-definitions]]", "[[FR-023-requirements-schemas]]", "[[DR-027-data-model-projected-from-two-carriers]]"]
tags: [issue]
severity: minor
kind: question
raised-by: agent
resolved: 2026-12-02
---

# How does a metric definition relate to a glossary term of the same name?

**What's unresolved.** The report-brief notation adds [[DT-019-metric-definition|metric definitions]] such as "revenue": a business definition plus calculation rule, unit, aggregation and worked example ([[FR-027-specify-an-information-need-as-report-brief-and-metric-definitions|FR-027]]). The glossary already holds "one canonical meaning per term, per bounded context" (`CLAUDE.md`). Once a project has both, "revenue" can be defined in two places. The human was asked during capture (2026-10-15) and chose to leave it open.

**Affects.** [[DT-019-metric-definition|GLO-019]], [[FR-027-specify-an-information-need-as-report-brief-and-metric-definitions|FR-027]], the future report-brief notation template ([[FR-023-requirements-schemas|FR-023]]), the glossary template, and the Tier-1 same-concept linking rule in `_system/workflows/relations.md`.

**Context / evidence.** [[SRC-009-additional-requirement-types|SRC-009]]: "most reporting disputes come from the same figure being understood differently". A precedent for two carriers of one concept is [[DR-027-data-model-projected-from-two-carriers|DR-027]]: a glossary term marked `stereotype: entity` is a stub that a `DM-` page supersedes.

**Options.**
1. **Metric page + reciprocal glossary link.** The metric definition is a requirement page; a glossary term of the same name gets a reciprocal `related:` link (Tier 1, like DM↔GLO); the two definitions must not contradict each other.
2. **Metric as a glossary stereotype.** The glossary gains `stereotype: metric` with the extra fields; there is no separate requirement page.
3. **Metrics only in the report-brief notation.** The glossary holds no metrics; a metric name never becomes a glossary term.
4. **Stub and supersede ([[DR-027-data-model-projected-from-two-carriers|DR-027]] pattern).** A glossary term may name a metric until a metric definition exists, which then supersedes it.

**Resolution.** Option 2, decided by the human on 2026-12-02: a metric is a
domain term with `stereotype: metric` and the extra fields of a metric
definition (calculation rule, unit, aggregation, worked example and the
rest listed in [[DT-019-metric-definition|DT-019]]). One page carries one
meaning, and a report brief links the metrics it shows. This follows the
merge of data-model pages into domain terms, which left one carrier per
concept. The stereotype is built together with
[[FR-027-specify-an-information-need-as-report-brief-and-metric-definitions|FR-027]].
