---
id: CON-004
type: constraint
title: Architecture is documented with the full arc42 template
status: draft
created: 2026-10-13
updated: 2026-11-19
sources: ["[[SRC-008-backlog-structuring-requirements]]"]
related: ["[[DT-006-building-block]]", "[[FR-003-configurable-requirements-hierarchy]]", "[[FR-005-link-a-requirement-to-a-building-block]]", "[[CON-003-systems42-is-built-with-systems42]]", "[[FR-006-architecture-documentation-arc42]]", "[[FR-007-record-the-level-1-building-block-view]]"]
tags: [constraint]
category: technical
---

# Architecture is documented with the full arc42 template

**Constraint.** The architecture of a system specified with Systems42 is documented with the complete arc42 template. Requirements that refer to the system's structure refer to its arc42 building block view (section 5). This holds both for projects using Systems42 and for Systems42 itself ([[CON-003-systems42-is-built-with-systems42|CON-003]]).

**Rationale / origin.** A decision made before [[SRC-008-backlog-structuring-requirements|SRC-008]] but never recorded in the wiki; the source states it as settled. The human confirmed (2026-10-13) that it binds both readings: every Systems42 project, and Systems42's own architecture. DR-033 (retired, now [systems42-dashboard FR-017](https://github.com/systems42-org/systems42-dashboard/blob/main/sys42/spec/wiki/functional-requirements/FR-017-browse-by-area-and-section.md)) already plans an arc42 area next to req42.

**Impact.** Backlog structuring depends on an existing building block view: use cases and functional requirements link to [[DT-006-building-block|building blocks]] ([[FR-005-link-a-requirement-to-a-building-block|FR-005]]), and block-scoped IDs and sub-indexes follow its levels ([[FR-020-block-scoped-requirement-ids|FR-020]], [[FR-022-hierarchical-sub-indexes|FR-022]]). The wiki has no arc42 content type and no building block view of Systems42 yet; both are planned as [[FR-006-architecture-documentation-arc42|FR-006]] and [[FR-007-record-the-level-1-building-block-view|FR-007]].
