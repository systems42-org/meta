---
id: FR-013
type: functional-requirement
title: Hide cross-references and metadata
status: draft
created: 2026-10-13
updated: 2026-10-31
sources: ["[[SRC-007-team-meeting-2026-10-12]]", "[[SRC-014-dashboard-building-block]]"]
related: ["[[STK-007-subject-matter-experts]]", "[[FR-011-configure-what-the-dashboard-shows]]"]
tags: [functional-requirement]
notation: agile
level: story
building-blocks: ["[[BB-001-dashboard]]"]
parent: ["[[FR-010-requirements-dashboard]]"]
priority: Should
release: backlog
lane: display
order:
goal: ["[[GOAL-002-reliable-specifications-faster]]"]
delivery: implemented
delivery-checked: 2026-10-31T18:44:57+01:00
---

# Hide cross-references and metadata

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-007-subject-matter-experts|subject matter expert]] reading the
dashboard I want **to hide cross-references and metadata in requirement text**,
so that **the requirement itself reads cleanly**.

**Acceptance criteria.** > follows [[acceptance-criteria]]
- Given a requirement page with wikilinks and ID references, when I switch the
  filter on, then the text shows plain wording without square brackets or IDs.
- Given I reload the page or come back later in the same browser, then my
  filter setting is kept (stored in the browser).
- Given another viewer, then my setting does not change their view.

## Hierarchy

- **Parent:** [[FR-010-requirements-dashboard|FR-010]].

> [!note] Open points
> - Stored per viewer in the browser, not server-side (human, 2026-10-13) —
>   unlike the shared hide list of [[FR-011-configure-what-the-dashboard-shows|FR-011]].
