---
id: BB-002
type: building-block
title: Metamodel
status: draft
created: 2026-12-01
updated: 2026-12-11
sources: ["[[SRC-042-requirements-for-types-and-templates]]"]
related: ["[[DT-027-metamodel]]"]
tags: [building-block]
parent: "[[CTX-001-systems42-scope]]"
drivers: ["[[FR-040-evolve-the-method]]", "[[QR-006-every-fact-in-one-place]]", "[[QR-007-understandable-for-maintainers]]", "[[QR-009-translatable]]"]
decisions: ["[[DR-035-explicit-metamodel]]", "[[DR-044-types-and-stereotypes-hold-the-rules-templates-hold-only-the-page]]"]
uses: []
location: sys42/method/metamodel/, sys42/method/templates/
state: current
superseded-by:
---

# Metamodel

> follows [[arc42]] (section 5, black box)

## Purpose / Responsibility

Holds the [[DT-027-metamodel|metamodel]]: the method's types, relations, frameworks and stereotypes, one page each, together with the page templates.

## Interfaces

- Read by agents and workflows to write and check pages.
- Read by [[BB-003-metamodel-check|BB-003]] for its consistency check, and shipped to projects by [[BB-004-product-export-and-sync|BB-004]].
