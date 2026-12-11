---
id: DT-036
type: domain-term
title: Project convention
status: draft
created: 2026-12-05
updated: 2026-12-11
sources: ["[[SRC-043-meta-directory-definitions]]"]
related: ["[[FR-046-apply-project-specific-conventions]]", "[[DT-029-specification-wiki]]", "[[QR-008-safe-evolution-of-derived-projects]]"]
tags: [domain-term]
aliases: []
translations: {}
bounded-context: Systems42
agreed: false
stereotype:
---

# Project convention

**Definition.** A rule of one project that adds to the method's schema, kept in the project's conventions file. Where it contradicts the schema it wins, and it names the decision record or constraint behind it.

**In context.** Agents read the project conventions before every run ([[FR-046-apply-project-specific-conventions|FR-046]]). The project owns them, and a method upgrade never overwrites them ([[QR-008-safe-evolution-of-derived-projects|QR-008]]).

**Distinguish from.**
- *The project's other adaptations*: its own stereotypes, templates and brand. They sit next to the conventions in the project's own folder but are variants, not rules.
- *Schema*: the method's rules, the same for every project.
