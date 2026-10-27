---
id: FR-034
type: functional-requirement
title: Show delivery status on the dashboard
status: draft
created: 2026-10-27
updated: 2026-10-27
sources: ["[[SRC-013-implement-loop-definition]]"]
related: ["[[FR-029-implement-requirements]]", "[[FR-031-track-requirement-delivery]]", "[[FR-010-requirements-dashboard]]", "[[FR-011-configure-what-the-dashboard-shows]]", "[[STK-007-subject-matter-experts]]", "[[STK-009-workshop-facilitator]]"]
tags: [functional-requirement]
notation: agile
level: story
parent: ["[[FR-029-implement-requirements]]", "[[FR-010-requirements-dashboard]]"]
priority: Could
release: backlog
lane: display
order:
goal: ["[[GOAL-004-spec-and-code-in-sync]]", "[[GOAL-005-fast-adoption]]"]
---

# Show delivery status on the dashboard

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-009-workshop-facilitator|workshop facilitator]] I want **the dashboard to show and filter requirements by delivery status**, so that **I can see what is implemented, partial or outdated without opening each page**.

**Acceptance criteria.** > follows [[acceptance-criteria]]
- Given requirements have delivery values, when I open a requirement in the dashboard, then its delivery status is shown as a badge.
- Given requirements have different delivery values, when I filter the dashboard by delivery status, then only matching requirements are shown.

**Hierarchy**

- **Parents:** [[FR-029-implement-requirements|FR-029]] and [[FR-010-requirements-dashboard|FR-010]].
