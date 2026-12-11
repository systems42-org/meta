---
id: DT-026
type: domain-term
title: Abstraction
status: draft
created: 2026-11-21
updated: 2026-11-21
sources:
- '[[SRC-037-recover-loop-definition]]'
related:
- '[[DT-025-recover-loop]]'
- '[[DT-006-building-block]]'
- '[[FR-036-recover-a-scope-into-a-recovery-report]]'
- '[[ACT-005-recover]]'
- '[[FR-035-recover-requirements-and-architecture-from-existing-code]]'
tags:
- domain-term
aliases:
- abstraction of code
bounded-context: Systems42 requirements workflow
agreed: false
stereotype: null
---

# Abstraction

**Definition.** A statement in the specification that names what a system does and why — a capability, boundary, building block or quality — at a level the code implements but never states as such.

**In context.** Requirements and architecture are both abstractions of the code. A finding of the [[DT-025-recover-loop|Recover loop]] is at the right level when it survives a refactoring that keeps the behaviour, names what and why rather than how, and is shorter than the code it stands for, grouping many code elements under one name. A finding that fails these tests is either lifted to the capability it serves, cut, or reported as a missing abstraction (a gap).

**Distinguish from.** Duplication: restating code, file lists, route lists or code comments in the wiki. Code names may appear in an recovery report as evidence, never as the content of a requirement or a [[DT-006-building-block|building block]].
