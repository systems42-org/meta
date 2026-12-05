---
id: DT-032
type: domain-term
title: Workflow
status: draft
created: 2026-12-05
updated: 2026-12-05
sources: ["[[SRC-043-meta-directory-definitions]]"]
related: ["[[DT-033-skill]]", "[[DT-003-capture]]", "[[DT-004-inspect]]", "[[DT-020-resolve]]", "[[DT-021-implement-loop]]", "[[DT-025-recover-loop]]"]
tags: [domain-term]
aliases: []
translations: {de: Arbeitsablauf}
bounded-context: Systems42 method
agreed: false
stereotype:
parent: []
source-of-truth:
attributes: []
relationships:
  - {to: "[[DT-033-skill]]", label: "activated by", kind: association}
---

# Workflow

**Definition.** A step-by-step procedure in `_system/workflows/` that an agent follows to operate the specification wiki: `capture.md`, `bootstrap.md`, inspect, resolve, etc. Each workflow defines the sequence of actions, gates, and outputs for one operation.

**In context.** AGENTS.md references workflows for detailed procedures. Any agent — or a human — can follow the same steps and get the same structural result. Workflows ensure consistency across runs and harnesses.

**Distinguish from.**
- *[[DT-033-skill|Skill]]*: a packaged agent capability that activates a workflow. The workflow is the procedure; the skill is the harness-specific entry point.
- *Loop* ([[DT-003-capture|Capture]], [[DT-004-inspect|Inspect]], [[DT-020-resolve|Resolve]], [[DT-021-implement-loop|Implement]], [[DT-025-recover-loop|Recover]]): a named operation in the systems42 method. Each loop has a corresponding workflow that defines its steps.
