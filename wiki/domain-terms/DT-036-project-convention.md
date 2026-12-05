---
id: DT-036
type: domain-term
title: Project convention
status: draft
created: 2026-12-05
updated: 2026-12-05
sources: ["[[SRC-043-meta-directory-definitions]]"]
related: ["[[DT-029-specification-wiki]]", "[[DT-002-starter-kit]]", "[[QR-008-safe-evolution-of-derived-projects]]"]
tags: [domain-term]
aliases: [custom convention, project override]
translations: {de: Projektkonvention}
bounded-context: Systems42 method
agreed: false
stereotype:
parent: []
source-of-truth:
attributes: []
relationships: []
---

# Project convention

**Definition.** A project-specific customization in `custom/` that overrides or extends the method conventions in AGENTS.md. Human-owned; never overwritten by method syncs.

**In context.** Every project is different. Project conventions are the escape hatch: project-specific rules, notations (in `custom/notations/`), and conventions that take precedence over the generic schema. Where a convention contradicts AGENTS.md, the convention wins, and it names the decision record or constraint behind it. The sync mechanism ([[QR-008-safe-evolution-of-derived-projects|QR-008]]) preserves project conventions when carrying method changes into derived projects.

**Distinguish from.**
- *AGENTS.md*: the generic method schema. Project conventions add to or override it.
- *Constraint* (`wiki/constraints/`): an external limit on the solution space. A project convention is an internal rule the team chose.
