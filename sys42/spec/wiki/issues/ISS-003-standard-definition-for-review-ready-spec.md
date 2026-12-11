---
id: ISS-003
type: issue
title: Which standard defines "review-ready", "contradiction-free" and "traceable"?
status: open
created: 2026-10-07
updated: 2026-12-02
sources: ["[[SRC-002-visions-and-goals]]", "[[SRC-009-additional-requirement-types]]"]
related: ["[[GOAL-002-reliable-specifications-faster]]", "[[FR-025-write-requirements-as-ears-sentences]]"]
tags: [issue]
severity: minor
kind: question
raised-by: agent
resolved: null
---

# Which standard defines "review-ready", "contradiction-free" and "traceable"?

**What's unresolved.** The human decided (2026-10-07) that a review-ready
specification is one with **no open contradictions** that is **fully
traceable**, and that these terms should be taken from an established standard
rather than invented. Which standard is not decided.

**Affects.** [[GOAL-002-reliable-specifications-faster|GOAL-002]] (its metric
"time to a review-ready specification" is only measurable once the end state is
defined); future glossary terms for *consistency* and *traceability*.

**Context / evidence.** Candidates named by the human: BABOK, IREB (CPRE), and
[[req42]]/arc42 — the latter is already the wiki's umbrella anchor ([[DR-007-req42-as-umbrella-anchor|DR-007]]).

**Options.**
1. req42/arc42 — consistent with the umbrella anchor; may be less formal on quality criteria.
2. IREB CPRE — widely taught quality criteria for requirements (consistent, traceable, verifiable…).
3. BABOK — business-analysis framing; broader than RE.
4. Combine: req42 as frame, IREB quality criteria as the precise definitions.
5. ISO/IEC/IEEE 29148: the international standard on requirements engineering, which defines quality characteristics of individual requirements and requirement sets. It came up in [[SRC-009-additional-requirement-types|SRC-009]], which says EARS ([[FR-025-write-requirements-as-ears-sentences|FR-025]]) fits it. Added as a candidate (human, 2026-10-15).

**Further definition.** On 2026-12-02 the human widened the question from
"which standard" to defining review-readiness as a whole: the standard, the
criteria as checks, the scope, what it produces, and the effect on
[[GOAL-002-reliable-specifications-faster|GOAL-002]]. Worked on in
[meta#125](https://github.com/systems42-org/systems42/issues/125).

**Resolution.**
