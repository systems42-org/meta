---
id: DT-001
type: domain-term
title: Living Spec
status: draft
created: 2026-10-06
updated: 2026-12-11
sources:
- '[[SRC-002-visions-and-goals]]'
- '[[SRC-043-meta-directory-definitions]]'
related:
- '[[GOAL-001-systems42-vision]]'
- '[[GOAL-003-current-spec-at-near-zero-maintenance]]'
- '[[GOAL-004-spec-and-code-in-sync]]'
- '[[DT-029-specification-wiki]]'
tags:
- domain-term
aliases:
- living specification
- GLO-001
- GLO-001-living-spec
bounded-context: Systems42
agreed: false
stereotype: null
---

# Living Spec

**Definition.** A specification that is the single source of truth for a
product's requirements and architecture knowledge, including the decisions
behind them, and stays current and consistent as new
sources arrive, instead of freezing at a point in time. When implementation
runs in tandem, a living spec is additionally kept in sync with the code — but
code sync is an optional extension, not part of the core meaning.

**In context.** From the source's "Purpose 2" ("Make the specification the single
source of truth… a living spec that always reflects the status of the product"),
[[SRC-002-visions-and-goals|SRC-002]]. Split on capture into two objectives:
staying current without code ([[GOAL-003-current-spec-at-near-zero-maintenance|GOAL-003]])
and spec–code sync ([[GOAL-004-spec-and-code-in-sync|GOAL-004]]).

**Distinguish from.** A conventional requirements document (frozen at a point in
time, goes stale as the product evolves). A [[DT-029-specification-wiki|specification wiki]]
is the structure that holds a living spec.

> [!note] Notes
> Definition broadened on 2026-10-07 (human decision): previously "kept
> continuously in sync with the implementation", which excluded analyst-only
> teams. Still `agreed: false` — the mechanism that keeps the spec current
> (what triggers an update, who/what verifies drift) is not yet captured as a
> requirement. Broadened on 2026-12-10 (human decision, [meta#166](https://github.com/systems42-org/systems42/issues/166)): the spec
> holds architecture knowledge and decisions as well as requirements.
