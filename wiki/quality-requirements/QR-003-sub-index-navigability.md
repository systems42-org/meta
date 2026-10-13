---
id: QR-003
type: quality-requirement
title: Sub-index navigability
status: draft
created: 2026-10-13
updated: 2026-10-13
sources: ["[[SRC-008-backlog-structuring-requirements]]"]
related: ["[[FR-022-hierarchical-sub-indexes]]", "[[GLO-012-sub-index]]", "[[GOAL-003-current-spec-at-near-zero-maintenance]]"]
tags: [quality-requirement]
attribute: maintainability
priority: should
testable: true
---

# Sub-index navigability

**Quality attribute.** Maintainability (ISO 25010: analysability) — a human or an LLM can locate the requirements of any part of the system quickly as the spec grows.

**Scenario (ATAM style).**
- **Source.** A requirements engineer or the LLM agent.
- **Stimulus.** Needs all requirements of one building block (e.g. the Dashboard's tiles).
- **Environment.** A grown spec with several building-block levels.
- **Response.** Reaches the matching [[GLO-012-sub-index|sub-index]] from the root index by following links only, without searching.
- **Measure.** At most **2 reads** from the root index to any building block's sub-index; no sub-index holds more than **~100 entries** (otherwise it is split by level). (Human-confirmed 2026-10-13.)

**Applies to.** [[FR-022-hierarchical-sub-indexes|FR-022]].
**Tensions.** A fixed read limit vs. deep building-block trees (Level 3+).
