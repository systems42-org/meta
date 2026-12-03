---
id: FR-028
type: functional-requirement
title: Resolve open Issues with the AI
status: draft
created: 2026-10-16
updated: 2026-12-01
sources: ["[[SRC-010-clarify-loop-definition]]"]
related: ["[[DT-020-resolve]]", "[[ACT-003-resolve]]", "[[FR-010-requirements-dashboard]]", "[[FR-017-define-consistency-rules-as-checkable-guardrails]]", "[[STK-002-requirements-engineers]]", "[[STK-001-business-analysts]]", "[[CON-001-human-decides-agent-proposes]]", "[[ISS-022-rename-the-clarify-loop-to-resolve]]"]
tags: [functional-requirement]
aliases: [FR-028-clarify-open-issues-with-the-ai, Clarify open Issues with the AI]
stereotype: agile
level: feature
parent: []
priority: Should
release: backlog
lane: backbone
order:
goal: ["[[GOAL-002-reliable-specifications-faster]]"]
---

# Resolve open Issues with the AI

## Story

As a [[STK-002-requirements-engineers|requirements engineer]] I want **to pick an open Issue from a dashboard, discuss it with the AI and have the spec updated with the outcome**, so that **open questions are settled quickly and the spec stays reliable**.

**PROBLEM / GOAL**

[[DT-003-capture|Capture]] and [[DT-004-inspect|Inspect]] both end in a list of Issues. Without the third loop, [[DT-020-resolve|Resolve]] ([[ACT-003-resolve]]), nothing turns an Issue into a spec change. The dashboard ([[FR-010-requirements-dashboard]]) presents the Issues; this feature adds the discuss-and-update step.

**Success metric(s).** Time from an Issue being opened to its resolution.

**Scope.** in: presenting the Issue list, choosing an Issue, discussing it with the AI, updating the spec or its rules on the human's request. · out: the AI deciding on its own ([[CON-001-human-decides-agent-proposes|CON-001]]); raising Issues (Capture, Inspect).

## Hierarchy

- **Parent:** none (sibling of [[FR-016-spec-inspection|FR-016]]).
- **Children:** none yet.

**Acceptance criteria.** > follows [[acceptance-criteria]]
- Given open Issues, when I open the dashboard, then the Issue list is shown with the spec and I can choose any open Issue.
- Given a discussed Issue, when I ask the AI to update the spec or its rules, then it makes exactly that change.
- Given a discussed Issue, when I have not asked for an update, then the spec is unchanged.

> [!note] Open points
> - Created at the human's request in the grilling round (2026-10-16); priority Should is the recommended default, not yet confirmed.
> - Whether the discussion happens inside the dashboard or in the harness chat is not stated by the source.
> - A story for changing rules/guardrails from a discussion (link [[FR-017-define-consistency-rules-as-checkable-guardrails|FR-017]]) was not requested.
