---
id: DT-033
type: domain-term
title: Skill
status: draft
created: 2026-12-05
updated: 2026-12-05
sources: ["[[SRC-043-meta-directory-definitions]]"]
related: ["[[DT-032-workflow]]", "[[DR-037-agents-md-and-agents-skills-as-canonical-locations]]", "[[QR-002-harness-independence]]"]
tags: [domain-term]
aliases: [agent skill]
translations: {de: Skill}
bounded-context: Systems42 method
agreed: false
stereotype:
parent: []
source-of-truth:
attributes: []
relationships:
  - {to: "[[DT-032-workflow]]", label: "activates", kind: association}
---

# Skill

**Definition.** A packaged agent capability in `.agents/skills/<name>/`, each containing a `SKILL.md` with instructions. Skills are the wiki's operational verbs — capture, inspect, implement, recover. Each is a self-contained procedure an agent can follow, regardless of which harness runs it.

**In context.** Skills live once in `.agents/skills/` ([[DR-037-agents-md-and-agents-skills-as-canonical-locations|DR-037]]); harness-specific folders (e.g. `.claude/skills/`) symlink to them. This supports [[QR-002-harness-independence|harness independence]] — the same skill works in Claude Code, Codex, or any other harness that reads the open conventions.

**Distinguish from.**
- *[[DT-032-workflow|Workflow]]*: the step-by-step procedure in `_system/workflows/`. A skill is the entry point that activates a workflow.
- *Loop*: the named method operation (Capture, Inspect, etc.). A skill packages it for agent execution.
