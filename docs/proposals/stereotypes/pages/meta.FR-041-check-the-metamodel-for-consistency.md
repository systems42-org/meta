---
id: FR-041
type: functional-requirement
title: Check the metamodel for consistency
status: draft
created: 2026-12-01
updated: 2026-12-01
sources: ["[[SRC-042-requirements-for-types-and-templates]]"]
related: ["[[DT-027-metamodel]]", "[[QR-006-every-fact-in-one-place]]", "[[FR-017-define-consistency-rules-as-checkable-guardrails]]", "[[DR-035-explicit-metamodel]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-040-evolve-the-method]]"]
building-blocks: ["[[BB-003-metamodel-check]]", "[[BB-002-metamodel]]"]
priority: Must
release: backlog
lane: backbone
order:
goal: []
---

# Check the metamodel for consistency

## Story

As a [[STK-008-founders-and-maintainers|maintainer]] I want **the [[DT-027-metamodel|metamodel]] checked automatically for consistency**, so that **a change leaves no contradiction or forgotten place behind**.

**Acceptance criteria.** > follows [[acceptance-criteria]]

- **Given** a rule such as "every field of a type appears in its template", **when** the check runs, **then** every violation is reported, naming the rule.

## Hierarchy

- **Parent:** [[FR-040-evolve-the-method|FR-040]].

> [!note] Open points
> - This checks the method, not a project's pages. Checking a project's pages is Inspect ([[FR-017-define-consistency-rules-as-checkable-guardrails|FR-017]]).
