---
id: FR-032
type: functional-requirement
title: Detect requirement drift
status: draft
created: 2026-10-27
updated: 2026-10-27
sources: ["[[SRC-013-implement-loop-definition]]"]
related: ["[[FR-029-implement-requirements]]", "[[FR-031-track-requirement-delivery]]", "[[DT-023-implementation-baseline]]", "[[ACT-002-inspect]]", "[[FR-016-spec-inspection]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-029-implement-requirements]]"]
priority: Should
release: backlog
lane: backbone
order:
goal: ["[[GOAL-004-spec-and-code-in-sync]]"]
---

# Detect requirement drift

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-002-requirements-engineers|requirements engineer]] I want **Inspect to compare delivered requirements with their implementation baseline**, so that **a changed specification cannot silently retain an out-of-date implementation claim**.

**Acceptance criteria.** > follows [[acceptance-criteria]]
- Given a requirement with delivery `implemented` or `partial`, when the delivery check runs, then it compares the current page with its implementation baseline while ignoring the `delivery` and `delivery-checked` fields.
- Given any other part of the requirement page has changed since the baseline, when the check runs, then it sets delivery to `outdated` and reports the page diff.
- Given the requirement changed only by a typo or another edit that may not change its meaning, when the check finds drift, then the previous delivery value is not restored until the human has reviewed the diff and explicitly confirmed that no functional change occurred.
- Given a requirement is already `outdated`, when Inspect runs again without new changes, then the same drift is reported without creating duplicate findings.
- Given a human requests an implementation PR to merge, when the branch has been updated from `main`, then the delivery check runs again and changed requirement criteria are rechecked before merge.

**Hierarchy**

- **Parent:** [[FR-029-implement-requirements|FR-029]].
