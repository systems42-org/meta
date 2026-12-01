---
id: ACT-003
type: activity-model
title: Resolve open Issues and update the spec
status: draft
created: 2026-10-16
updated: 2026-12-01
sources: ["[[SRC-010-clarify-loop-definition]]", "[[SRC-013-implement-loop-definition]]"]
related: ["[[DT-020-resolve]]", "[[ACT-001-capture]]", "[[ACT-002-inspect]]", "[[FR-028-resolve-open-issues-with-the-ai]]", "[[ISS-008-clarify-loop-is-referenced-but-undefined]]", "[[ISS-009-inspect-vocabulary-collides-with-constraint-type]]", "[[FR-029-implement-requirements]]", "[[FR-033-warn-on-changes-to-delivered-requirements]]", "[[ISS-022-rename-the-clarify-loop-to-resolve]]"]
tags: [activity-model]
aliases: [ACT-003-clarify, Clarify open Issues and update the spec]
actors: []           # "Human" and "AI" — generic, as in ACT-001 and ACT-002
trigger: A human wants to improve the existing spec by deciding open Issues or by providing new rules or guardrails
---

# Resolve open Issues and update the spec

**Trigger.** A human wants to improve the existing spec — by deciding open Issues, or by providing new rules/guardrails.

**Flow.**
1. AI — presents the spec and the list of Issues, as a dashboard.
2. Human — picks any Issue and discusses it with the AI.
3. Human — asks the AI to update the spec (or the rules/guardrails/constraints) with the findings of the discussion.
4. AI — updates the spec as asked.
5. AI — when the update changes a functional requirement with delivery `implemented` or `partial`, warns the human that its delivery becomes `outdated` and needs an implementation check.

**Outcome.** The discussed Issue is settled in the spec (or its rules); the Issue is `resolved`, or `wontfix` when the human decides not to act on it.

**Exceptions.**
- The discussion settles nothing → the Issue stays open; the spec is unchanged.
- The human changes rules instead of content → the next [[ACT-002-inspect|Inspect]] checks against the new rules.

**Related.** [[DT-020-resolve]]. Fed by [[ACT-001-capture]] (step 4) and [[ACT-002-inspect]] (step 2). Product behaviour: [[FR-028-resolve-open-issues-with-the-ai]]. Delivery warning: [[FR-033-warn-on-changes-to-delivered-requirements]].

> [!assumption]
> Step 4 is implied by "humans ask the AI to update the spec"; the source lists three steps. Which stakeholder roles may run Resolve, and whether the human may pick an Issue outside the dashboard, is not stated. Marking the Issue resolved is assumed, not stated.
