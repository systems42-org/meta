---
id: FR-043
type: functional-requirement
title: Capture a source
status: draft
created: 2026-12-04
updated: 2026-12-12
sources: ["[[SRC-005-capture-loop-definition]]", "[[SRC-013-implement-loop-definition]]", "[[SRC-052-chained-runs-and-sources-from-outside-the-inbox]]"]
related: ["[[DT-003-capture]]", "[[ACT-001-capture]]"]
tags: [functional-requirement]
stereotype: agile
level: feature
parent: []
building-blocks: []
priority: Must
lane: backbone
order:
goal: ["[[GOAL-002-reliable-specifications-faster]]", "[[GOAL-003-current-spec-at-near-zero-maintenance]]"]
delivery:
delivery-checked:
---

# Capture a source

## Story

As someone who brings requirements or architecture knowledge into the spec I
want **to hand a source to the AI and have its content filed and
cross-linked**, so that **new knowledge reaches the spec without me rewriting
or sorting it**.

**Roles.** [[STK-001-business-analysts|Business analysts]],
[[STK-002-requirements-engineers|requirements engineers]],
[[STK-003-product-owners|product owners]],
[[STK-004-software-system-architects|software/system architects]],
[[STK-005-development-teams|development teams]],
[[STK-006-it-management|IT management]],
[[STK-007-subject-matter-experts|subject matter experts]],
[[STK-009-workshop-facilitator|workshop facilitators]] and
[[STK-011-power-users|power users]].

**PROBLEM / GOAL**

[[DT-003-capture|Capture]] ([[ACT-001-capture]]) is the entry point of all
knowledge into the spec. A human provides a source and triggers the AI. The AI
transforms the source into clean, uniform markdown, files each part into the
sections of the spec it belongs to and cross-links it. Whatever fits no section
becomes a question or an Issue for a human to answer.
An opening round of questions comes before the pages are written, and a closing
round before the commit.

**Success metric(s).** Not yet set.

**Scope.** in: transforming a source into clean, uniform markdown; filing each
part into the sections of the spec it belongs to; cross-linking; questions or
Issues for what cannot be filed; the formats of sources
([[FR-002-multi-format-source-capture|FR-002]]); meeting transcripts
([[FR-014-capture-a-meeting-transcript|FR-014]]); the warning on changes to
delivered requirements
([[FR-033-warn-on-changes-to-delivered-requirements|FR-033]]). · out: checking
what was filed ([[DT-004-inspect|Inspect]]); answering the questions and Issues
([[DT-020-resolve|Resolve]]).

## Hierarchy

- **Parent:** none.
- **Children:** [[FR-002-multi-format-source-capture|FR-002]],
  [[FR-014-capture-a-meeting-transcript|FR-014]],
  [[FR-057-capture-a-source-that-is-not-yet-in-the-inbox|FR-057]].

> [!note] Open points
> - No success metric yet.
> - The archiving of the source is in no source, so this page does not state it
>   ([meta#165](https://github.com/systems42-org/systems42/issues/165)).
