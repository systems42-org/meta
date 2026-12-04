---
id: FR-042
type: functional-requirement
title: Carry method changes into derived projects
status: draft
created: 2026-12-01
updated: 2026-12-04
sources: ["[[SRC-042-requirements-for-types-and-templates]]"]
related: ["[[QR-008-safe-evolution-of-derived-projects]]", "[[DT-002-starter-kit]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-040-evolve-the-method]]"]
building-blocks: ["[[BB-004-product-export-and-sync]]"]
priority: Must
release: backlog
lane: backbone
order:
goal: []
---

# Carry method changes into derived projects

## Story

As a [[STK-008-founders-and-maintainers|maintainer]] I want **a method change to reach existing projects**, so that **projects stay current without redoing their work**.

**Acceptance criteria.** > follows [[acceptance-criteria]]

- **Given** a project that changed product files or set its own language, **when** a method change is carried into it, **then** those changes are kept or reported, never silently overwritten.

## Hierarchy

- **Parent:** [[FR-040-evolve-the-method|FR-040]].
