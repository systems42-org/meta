---
id: FR-030
type: functional-requirement
title: Approve and build a requirement slice
status: draft
created: 2026-10-27
updated: 2026-12-01
sources: ["[[SRC-013-implement-loop-definition]]"]
related: ["[[FR-029-implement-requirements]]", "[[ACT-004-implement]]", "[[DT-024-use-case-slice]]", "[[CON-001-human-decides-agent-proposes]]", "[[STK-002-requirements-engineers]]", "[[STK-005-development-teams]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-029-implement-requirements]]"]
priority: Should
release: backlog
lane: backbone
order:
goal: ["[[GOAL-004-spec-and-code-in-sync]]", "[[GOAL-007-faster-product-delivery-with-ai]]"]
---

# Approve and build a requirement slice

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-005-development-teams|development team]] I want **an implementation run to start from a human-approved plan for a bounded requirement slice**, so that **the work and its verification stay aligned with the intended outcome**.

**Acceptance criteria.** > follows [[acceptance-criteria]]
- Given a selected directly implementable FR or use-case slice, when the agent checks readiness, then it lists the selected criteria, every open Issue, and every applicable quality requirement and constraint, marking each as blocking or non-blocking for this slice.
- Given a blocking question for the selected slice, when readiness is reviewed, then the agent routes it to [[ACT-003-resolve|Resolve]] and does not implement around it.
- Given the readiness assessment, when the agent proposes a plan, then the plan starts with a short summary and names the selected criteria, intended files, approach and check for each criterion, and out-of-scope work.
- Given a plan that the human has not approved, when the implementation run begins, then no deliverable is changed.
- Given the human has approved the plan, when the agent builds the selected slice, then every commit carries an `Implements: FR-NNN` trailer and the work is on a branch named `implement/<id>-<slug>`.
- Given implementation work changes the selected criteria, behaviour, dependencies or removes behaviour, when the proposed outcome changes, then the agent asks for renewed approval before proceeding.
- Given only the files touched differ from the plan while the outcome stays the same, when the agent completes the work, then it lists those files in the PR without requesting renewed approval.
- Given implementation work is complete, when the agent checks it, then each selected criterion is marked pass, fail or not verified with its evidence, and code, templates, workflows and other deliverables are checked against their criteria.
- Given the agent prepares the PR, when it is ready for review, then its description contains the approved plan and criterion-by-criterion results and evidence, including anything not verified.
- Given the branch is updated from `main` before merge, when a selected requirement page changed on `main`, then the agent rechecks the affected criteria before the human merges.
- Given an Implement PR is ready to merge, when it reaches `main`, then a human reviews and merges it; the agent does not merge its own PR.

**Hierarchy**

- **Parent:** [[FR-029-implement-requirements|FR-029]].
