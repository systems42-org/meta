---
id: CON-003
type: constraint
title: Systems42 is built with Systems42
status: draft
created: 2026-10-07
updated: 2026-10-13
sources: ["[[SRC-004-additional-requirements]]", "[[SRC-007-team-meeting-2026-10-12]]"]
related: ["[[GLO-002-starter-kit]]", "[[STK-008-founders-and-maintainers]]", "[[ISS-006-separate-product-from-project-content]]", "[[GOAL-001-systems42-vision]]"]
tags: [constraint]
category: organizational
---

# Systems42 is built with Systems42

**Constraint.** The requirements of Systems42 are captured and maintained with
Systems42 itself, in this repository (`systems42/meta`). The shipped product —
the [[GLO-002-starter-kit|Starter Kit]] with its templates, anchors, workflows,
skills and dashboard — is a by-product of this process.

**Rationale / origin.** Human decision during the capture of
[[SRC-004-additional-requirements|SRC-004]] (2026-10-07); the repository name
"meta" reflects it. Every product capability has to prove itself on this project
first (dogfooding), which also backs the vision's credibility. Repository-level
decision: [[0028-systems42-built-with-itself|ADR-0028]].

**Impact.** Requirements on the product (e.g. [[FR-001-order-objectives-by-importance|FR-001]])
arise from using it here. Product files and project content currently share one
repository; how to separate them later is open —
[[ISS-006-separate-product-from-project-content|ISS-006]].

**Working agreements** (team meeting 2026-10-12,
[[SRC-007-team-meeting-2026-10-12|SRC-007]]; "drink your own champagne"):
- All new content starts as `draft`; the status is otherwise ignored for now.
- Branches are fine for individual experiments; coordination happens directly
  on `main`, merged by agreement.

These operate within the commit policy in `CLAUDE.md` (drafts and Issues to
`main`; promotions and schema changes by PR), which stays unchanged (human,
2026-10-13).
