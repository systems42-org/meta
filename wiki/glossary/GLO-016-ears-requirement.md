---
id: GLO-016
type: glossary-term
title: EARS requirement
status: draft
created: 2026-10-15
updated: 2026-10-27
sources: ["[[SRC-009-additional-requirement-types]]", "[[SRC-012-functional-requirement-level-and-notation]]"]
related: ["[[GLO-013-requirement-notation]]", "[[GLO-015-requirements-schema]]", "[[FR-025-write-requirements-as-ears-sentences]]", "[[MoSCoW]]"]
tags: [glossary]
aliases: [EARS, EARS sentence, Easy Approach to Requirements Syntax]
bounded-context: Systems42 method
agreed: false
stereotype:
---

# EARS requirement

**Definition.** A single, testable requirement written as one sentence in one of the five EARS patterns (Easy Approach to Requirements Syntax, Alistair Mavin et al.), which make trigger, state and response explicit.

**In context.** The EARS requirement notation ([[FR-025-write-requirements-as-ears-sentences|FR-025]]). The obligation (*shall / should / may*) is part of the sentence. The priority ([[MoSCoW]]) is a separate field, so the two are never mixed up. The source says EARS fits ISO/IEC/IEEE 29148.

**Distinguish from.** *Prose requirement with acceptance criteria*: for rules with exceptions, or rules that need context and don't fit one sentence ([[FR-026-write-requirements-in-prose-with-acceptance-criteria|FR-026]]). User story: a unit of planning that states a goal, not a rule.

> [!note] Notes
> The source names "five sentence patterns" without listing them. In the EARS literature they are ubiquitous, event-driven (*When*), state-driven (*While*), unwanted behaviour (*If … then*) and optional feature (*Where*). That list is method knowledge and belongs in an EARS anchor, which is parked with [[FR-023-requirements-schemas|FR-023]].
