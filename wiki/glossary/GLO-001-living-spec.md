---
id: GLO-001
type: glossary-term
title: Living Spec
status: draft
created: 2026-10-06
updated: 2026-10-06
sources: []
related: ["[[GOAL-001-systems42-vision]]"]
tags: [glossary]
aliases: ["living specification"]
bounded-context: Systems42
agreed: false
stereotype:
---

# Living Spec

**Definition.** The specification is the single source of truth for a product:
it is kept continuously in sync with the implementation, rather than drifting
from it the way a one-off, point-in-time spec document does.

**In context.** Named in [[GOAL-001-systems42-vision|GOAL-001]] Purpose 2 ("Make
the specification the single source of truth for all other product information").
The stated advantage is avoiding constant reverse-engineering of source code to
keep it in sync with the spec — the spec stays current instead.

**Distinguish from.** A conventional requirements document (frozen at a point in
time, goes stale as the product evolves). The wiki itself (`wiki/`) is this
system's own implementation of a living spec, per the Karpathy LLM-wiki pattern.

> [!note] Notes
> Not yet `agreed: true` — the mechanism that keeps the spec "always in sync"
> (what triggers an update, who/what verifies drift) hasn't been captured as a
> requirement yet. Drawn from `raw/Visions and Goals.md`, which is still
> un-ingested in full (no [[SRC-NNN]] provenance record exists for it yet; this
> page captures only the one term, not a full ingest of that source).
