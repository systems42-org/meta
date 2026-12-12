---
id: BB-004
type: building-block
title: Product export and sync
status: draft
created: 2026-12-01
updated: 2026-12-11
sources: ["[[SRC-042-requirements-for-types-and-templates]]"]
related: ["[[DT-002-starter-kit]]"]
tags: [building-block]
parent: "[[CTX-001-systems42-scope]]"
drivers: ["[[FR-042-carry-method-changes-into-derived-projects]]", "[[QR-008-safe-evolution-of-derived-projects]]"]
decisions: ["[[DR-044-types-and-stereotypes-hold-the-rules-templates-hold-only-the-page]]"]
uses: ["[[BB-002-metamodel]]"]
location: sys42/method/scripts/new-project.sh
state: current
superseded-by:
---

# Product export and sync

> follows [[arc42]] (section 5, black box)

## Purpose / Responsibility

Creates a new project from the product (`new`) and refreshes the product files in an existing one (`sync`). An allow-list says which files are product, and migrations carry restructures into derived projects.

## Interfaces

- Run by a maintainer or a project's team, through the new-project skill.
- Ships the [[BB-002-metamodel|metamodel]] together with the schema, anchors, workflows, skills and docs.
