---
id: GLO-011
type: glossary-term
title: Backlog axis
status: draft
created: 2026-10-13
updated: 2026-10-15
sources: ["[[SRC-008-backlog-structuring-requirements]]", "[[SRC-009-additional-requirement-types]]"]
related: ["[[GLO-009-goal-level]]", "[[GLO-006-building-block]]", "[[FR-004-choose-the-hierarchy-vocabulary-per-project]]", "[[FR-019-choose-a-hierarchy-per-building-block]]", "[[GLO-015-requirements-schema]]", "[[GLO-013-requirement-notation]]"]
tags: [glossary]
aliases: [structuring axis, decomposition hierarchy]
bounded-context: Systems42 method
agreed: false
stereotype:
---

# Backlog axis

**Definition.** The hierarchy along which the functional requirements of a project are decomposed and projected, given by a configured vocabulary of 2–4 levels: by default **Epic → Feature → Story** (req42 section 04); presets include Cockburn [[GLO-009-goal-level|goal levels]] and Use Case → Activity → Subactivity.

**In context.** One axis is configured per project ([[FR-003-configurable-requirements-hierarchy|FR-003]], [[FR-004-choose-the-hierarchy-vocabulary-per-project|FR-004]]); items on another vocabulary remain available and are linked ("realized by"). Per-building-block axes are a later option ([[FR-019-choose-a-hierarchy-per-building-block|FR-019]]).

A backlog axis is the hierarchy half of a [[GLO-015-requirements-schema|requirements schema]]; the [[GLO-013-requirement-notation|requirement notation]] is the other half, and both are chosen together (human, 2026-10-15).

**Distinguish from.** [[GLO-006-building-block|Building block]] — the static structure; never a third backlog axis, only a cross-reference. [[GLO-013-requirement-notation|Requirement notation]] — how each requirement is written, not how they are arranged.
