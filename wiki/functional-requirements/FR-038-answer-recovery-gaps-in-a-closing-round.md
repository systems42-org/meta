---
id: FR-038
type: functional-requirement
title: Answer recovery gaps in a closing round
status: draft
created: 2026-11-21
updated: 2026-11-22
sources: ["[[SRC-037-recover-loop-definition]]"]
related: ["[[FR-035-recover-requirements-and-architecture-from-existing-code]]", "[[FR-036-recover-a-scope-into-a-recovery-report]]", "[[ACT-005-recover]]", "[[ACT-001-capture]]", "[[CON-001-human-decides-agent-proposes]]", "[[STK-002-requirements-engineers]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-035-recover-requirements-and-architecture-from-existing-code]]"]
building-blocks: []
priority: Should
release: unscheduled
lane: backbone
order: 3
goal: ["[[GOAL-004-spec-and-code-in-sync]]", "[[GOAL-006-predictable-change-effort]]"]
delivery: implemented
delivery-checked: 2026-11-22T19:41:09+01:00
---

# Answer recovery gaps in a closing round

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-002-requirements-engineers|requirements engineer]] I want **the Recover run to ask me its gaps one at a time, openly where only I know the answer, and to record my answers in the report**, so that **the report holds my knowledge of the system, not my nod to the agent's guesses, and reaches Capture as part of a fixed source**.

**Acceptance criteria.** > follows [[acceptance-criteria]]

Unlike the closing round of [[ACT-001-capture|Capture]], which asks every question in one message, this round asks one gap at a time.

- **Given** a finished run, **when** the agent asks the gaps, **then** it asks **one gap per message**, top-down from goals and context to features and building blocks, and waits for the answer before asking the next.
- **Given** a gap about intent — a goal, a stakeholder, a rationale, a measure or target, or whether observed behaviour is wanted — **when** the agent asks it, **then** it asks an **open question**, says what the code shows, and lists, under a label that says they **may apply**, the existing wiki pages it found — stakeholders, goals, constraints, requirements or issues — each as a link to its file. It never presents them as already linked to the finding.
- **Given** an intent gap, **when** existing pages fit it well, **then** the agent may name them as candidates; **when** none fits well, **then** it names no candidate and leaves the question fully open. It never invents a candidate.
- **Given** a gap that is a choice between named options, such as how to capture a finding, **when** the agent asks it, **then** it lists the options and may recommend one.
- **Given** an answer that settles or changes a later gap, **when** the agent asks the next one, **then** it rephrases or drops that gap instead of asking it as written.
- **Given** a fact the wiki, the sources or the repository can answer, **when** the agent prepares a gap, **then** it looks it up instead of asking.
- **Given** the human's answers, **when** the agent records them, **then** each gap in the report keeps the pages that may apply, as links, each answered gap shows the answer, and each unanswered or deferred gap stays marked open.
- **Given** the report with its answers, **when** the human hands it to Capture, **then** the report is not edited again; open gaps are asked in Capture's closing round or become Issues.

## Hierarchy

- **Parent:** [[FR-035-recover-requirements-and-architecture-from-existing-code|FR-035]].
