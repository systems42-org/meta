---
id: BB-005
type: building-block
title: Workflows
status: draft
created: 2026-12-08
updated: 2026-12-08
sources: ["[[SRC-048-a-loop-s-procedure-belongs-in-its-skill]]"]
related: ["[[DT-003-capture]]", "[[DT-004-inspect]]", "[[DT-020-resolve]]"]
tags: [building-block]
parent: "[[CTX-001-systems42-scope]]"
drivers: []
decisions: ["[[DR-037-agents-md-and-agents-skills-as-canonical-locations]]"]
uses: ["[[BB-002-metamodel]]"]
location: _system/workflows/
state: outdated
superseded-by: "[[BB-006-loop-skills]]"
---

# Workflows

> follows [[arc42]] (section 5, black box)

## Purpose / Responsibility

Holds the procedure of each loop as one file, `_system/workflows/<loop>.md`: Bootstrap, Capture, Implement, Inspect, Recover, Relations, Report and Resolve. Thin skills in `.agents/skills/` say when a loop applies and point to its workflow. Only Capture, Implement and Recover have such a skill. Inspect, Report and Resolve run through the umbrella skill `requirements-wiki`. The questioning pass before writing is a separate skill, `grill-requirements`.

## Interfaces

- Read by the agent when a skill or `AGENTS.md` points to a workflow.
- Reads the templates and types of the [[BB-002-metamodel|metamodel]].
- Shipped to derived projects by [[BB-004-product-export-and-sync|product export and sync]].

## Open issues

Checks appear in up to three places (workflow, skill, umbrella skill) and drift apart. Five loops have no command of their own. [[BB-006-loop-skills]] replaces this block.
