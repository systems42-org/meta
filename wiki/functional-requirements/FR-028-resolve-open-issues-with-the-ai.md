---
id: FR-028
type: functional-requirement
title: Resolve an open Issue
status: draft
created: 2026-10-16
updated: 2026-12-04
sources: ["[[SRC-010-clarify-loop-definition]]"]
related: ["[[DT-020-resolve]]", "[[ACT-003-resolve]]", "[[FR-010-requirements-dashboard]]", "[[FR-017-define-consistency-rules-as-checkable-guardrails]]", "[[STK-002-requirements-engineers]]", "[[STK-001-business-analysts]]", "[[CON-001-human-decides-agent-proposes]]", "[[ISS-022-rename-the-clarify-loop-to-resolve]]"]
tags: [functional-requirement]
aliases: [FR-028-clarify-open-issues-with-the-ai, Clarify open Issues with the AI, Resolve open Issues with the AI]
stereotype: agile
level: feature
parent: []
priority: Should
release: backlog
lane: backbone
order:
goal: ["[[GOAL-002-reliable-specifications-faster]]"]
---

# Resolve an open Issue

## Story

As a [[STK-002-requirements-engineers|requirements engineer]] I want **to pick an open Issue from the list of open Issues, discuss it with the AI and have the pages or notes it concerns updated with the outcome**, so that **open questions are settled quickly and the spec stays reliable**.

**PROBLEM / GOAL**

[[DT-003-capture|Capture]] and [[DT-004-inspect|Inspect]] both end in a list of Issues. Without the third loop, [[DT-020-resolve|Resolve]] ([[ACT-003-resolve]]), nothing turns an Issue into a change of the pages or notes it concerns.

**Success metric(s).** Time from an Issue being opened to its resolution.

**Scope.** in: presenting the Issue list, choosing an Issue, discussing it with the AI, updating the pages or notes it concerns, or the rules, on the human's request. · out: the AI deciding on its own ([[CON-001-human-decides-agent-proposes|CON-001]]); raising Issues (Capture, Inspect).

**Acceptance criteria.** > follows [[acceptance-criteria]]
- Given open Issues, when I start Resolve, then the list of open Issues is shown and I can choose any of them.
- Given a discussed Issue, when I decide it and ask the AI to apply my decision, then the AI changes exactly the pages or notes the Issue concerns, or the rules, as I asked, and sets the Issue to `resolved`.
- Given my decision settles only a part of the Issue, when the AI has applied that part, then the Issue says what is settled and what is left, and its status is `in-progress`.
- Given a discussed Issue, when I decide that it will not be acted on, now or later, then the AI sets the Issue to `wontfix` and changes no other page or note.
- Given a discussed Issue, when I postpone it or decide nothing, then the Issue keeps its status and no other page or note is changed.

## Hierarchy

- **Parent:** none (sibling of [[FR-016-spec-inspection|FR-016]]).
- **Children:** none yet.
