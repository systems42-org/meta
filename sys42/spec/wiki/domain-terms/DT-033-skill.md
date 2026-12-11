---
id: DT-033
type: domain-term
title: Skill
status: draft
created: 2026-12-05
updated: 2026-12-11
sources: ["[[SRC-043-meta-directory-definitions]]"]
related: ["[[BB-006-loop-skills]]", "[[DR-037-agents-md-and-agents-skills-as-canonical-locations]]", "[[QR-002-harness-independence]]", "[[FR-049-keep-each-loop-s-procedure-in-one-skill]]"]
tags: [domain-term]
aliases: [agent skill]
translations: {}
bounded-context: Systems42
agreed: false
stereotype:
---

# Skill

**Definition.** A packaged procedure an agent loads by name: one folder with a `SKILL.md` and, for a long procedure, reference files. Systems42 ships one skill per loop, named `sys42-<loop>`, plus `sys42-new-project`.

**In context.** A skill is the only home of its loop's procedure ([[FR-049-keep-each-loop-s-procedure-in-one-skill|FR-049]], [[BB-006-loop-skills|BB-006]]). Skills live once in the open-convention folder and reach Claude Code through links, so every harness reads the same copy ([[DR-037-agents-md-and-agents-skills-as-canonical-locations|DR-037]], [[QR-002-harness-independence|QR-002]]). The `sys42-` prefix keeps them apart from a host repository's own skills.

**Distinguish from.**
- *Loop*: what is done, such as [[DT-003-capture|Capture]] or [[DT-004-inspect|Inspect]]. The skill is how an agent is told to do it.
