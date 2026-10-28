---
id: FR-011
type: functional-requirement
title: Configure what the dashboard shows
status: draft
created: 2026-10-13
updated: 2026-10-28
sources: ["[[SRC-007-team-meeting-2026-10-12]]", "[[SRC-013-implement-loop-definition]]", "[[SRC-014-dashboard-building-block]]"]
related: ["[[DR-033-dashboard-three-areas-two-levels-hide-list]]", "[[STK-009-workshop-facilitator]]", "[[FR-029-implement-requirements]]", "[[FR-034-show-delivery-status-on-the-dashboard]]"]
tags: [functional-requirement]
notation: agile
level: story
building-blocks: ["[[BB-001-dashboard]]"]
parent: ["[[FR-010-requirements-dashboard]]"]
priority: Should
release: backlog
lane: display
order:
goal: ["[[GOAL-005-fast-adoption]]"]
delivery: implemented
delivery-checked: 2026-10-28T22:47:00+01:00
---

# Configure what the dashboard shows

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-009-workshop-facilitator|workshop facilitator]] I want **to choose which areas and sections the dashboard
shows**, so that **a small project is not cluttered by sections it does not
use**.

**Acceptance criteria.** > follows [[acceptance-criteria]]
- Given the Configure dialog, when the facilitator hides a section, then it no
  longer appears for any viewer, while its route and search hits remain.
- Given the dashboard is restarted, then the hidden sections stay hidden.

## Hierarchy

- **Parent:** [[FR-010-requirements-dashboard|FR-010]].

> [!done] Implemented
> By [[DR-033-dashboard-three-areas-two-levels-hide-list|DR-033]]: a hide list
> in `_system/dashboard.yaml`, written from the facilitator-only Configure
> dialog. Recorded so the backlog reflects it.

> [!note] Delivery evidence
> The facilitator-only Configure dialog persists hidden sections in `_system/dashboard.yaml`. Routes remain addressable, and global search indexes all wiki pages without consulting the hidden-section list. Existing tests cover hidden-area routes; the route/search behavior was also reviewed in the dashboard route and search implementation. The possible test-coverage gap remains a hint, not an Issue, as the human decided (2026-10-27; [[SRC-013-implement-loop-definition|SRC-013]]). Rechecked 2026-10-28: the later `building-blocks:` assignment to [[BB-001-dashboard|BB-001]], the added source and the new `updated:` date change no story text or acceptance criterion; the human confirmed this as a non-functional change, so delivery stays `implemented`.

## History

> The minutes also asked to persist dashboard settings "in a database instead
> of only a browser cookie". The hide list is already stored server-side, so
> the item was judged out of date and dropped (human, 2026-10-13).
