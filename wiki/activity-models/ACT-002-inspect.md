---
id: ACT-002
type: activity-model
title: Inspect the spec against its guardrails
status: draft
created: 2026-10-06
updated: 2026-10-16
sources: ["[[raw/sources/SRC-006-inspect-loop-definition]]", "[[SRC-013-implement-loop-definition]]"]
related: ["[[DT-004-inspect]]", "[[ACT-001-capture]]", "[[ISS-009-inspect-vocabulary-collides-with-constraint-type]]", "[[DT-020-clarify]]", "[[ACT-003-clarify]]", "[[ISS-008-clarify-loop-is-referenced-but-undefined]]", "[[FR-029-implement-requirements]]", "[[FR-032-detect-requirement-drift]]", "[[ACT-005-recover]]"]
tags: [activity-model]
actors: []           # "Human" and "AI" — no [[STK-...]] pages exist yet; same open question as ACT-001
trigger: Automatic (after a capture, or at fixed intervals) or an explicit human request
---

# Inspect the spec against its guardrails

**Trigger.** One of
- an automatic event — a [[ACT-001-capture|Capture]] has just finished;
- a schedule — a fixed interval has elapsed;
- a human explicitly asks for an inspection.

**Flow.**
1. AI — checks the content of the spec against the predefined rules / guardrails (see [[ISS-009-inspect-vocabulary-collides-with-constraint-type]] for what "constraints" means here).
2. AI — adds every consistency finding to the list of Issues, to be clarified by a human (→ [[ACT-003-clarify|Clarify]]).
3. AI — runs the delivery drift check for requirements marked `implemented` or `partial`; when requirement content changed after its implementation baseline, it marks delivery `outdated` and reports the diff.

**Outcome.** Requirement content is unchanged; the list of Issues holds one entry per consistency finding, and changed delivered requirements are marked `outdated` with their diffs available for review.

**Exceptions.**
- No finding → no Issue, the loop ends silently.
- A finding duplicates an existing open Issue → extend that Issue rather than file a second one.

**Related.** [[DT-004-inspect]], [[FR-029-implement-requirements]] and [[FR-032-detect-requirement-drift]]. The wiki's own instance of this loop is `_system/workflows/inspect.md`, with `_system/workflows/relations.md` as its edge-graph sub-check.

> [!assumption]
> The actors are a generic "Human" and "the AI"; the source does not say which stakeholder roles may trigger an inspection. The wiki's own instance also auto-fixes high-confidence mechanical findings (exact-match broken links) instead of filing them, which the source does not provide for — put to the human as an open question, see the log.
