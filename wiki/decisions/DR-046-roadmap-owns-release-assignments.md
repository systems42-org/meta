---
id: DR-046
type: decision-record
title: Roadmap owns release assignments
status: draft
created: 2026-12-06
updated: 2026-12-06
sources: ["[[SRC-047-record-roadmap-entries]]"]
related: []
tags: [decision-record]
aliases: []
kind: architecture
decided: 2026-12-06
decision-makers: []
consulted: []
informed: []
drivers: ["[[FR-048-record-roadmap-entries]]"]
amends: ["[[DR-018-projections-from-typed-edges]]"]
superseded-by: []
---

# Roadmap owns release assignments

> follows [[MADR]]

## Context and Problem Statement

The [[projection.story-map|story map]] and [[projection.backlog-ranking|backlog ranking]] use the `release` field on requirement pages. R5 (Roadmap) introduces a place to plan what a release delivers, who is responsible, and when. Storing the same story assignment on both pages would give the team two places to update delivery scope.

## Considered Options

1. Keep release assignments on the stories. Existing views can keep reading `release`, and each requirement shows its assignment directly. Moving several stories means editing each story page.
2. Record release assignments on the roadmap entries. Product owners can move scope by editing the release entries. Existing assignments need a migration. The story map and ranked backlog must read the roadmap links.

## Decision Outcome

Choose **roadmap entries** as the source for release assignments. Product owners can change what a release delivers by editing its roadmap entry. The story map and ranked backlog derive release grouping from those assignments. This amends the source of release grouping in [[DR-018-projections-from-typed-edges|the projection decision]].

### Consequences

- Moving work between releases changes the roadmap entries. Stories retain their own requirement content.
- Existing projects need a one-time migration from named legacy `release` values. The `release` field is removed after successful migration. A story without a roadmap release assignment is unplanned. [[FR-048-record-roadmap-entries|The roadmap story]] specifies migration behavior.
- Meta defines the new projection inputs and checks the source data. The dashboard checks the rendered release grouping.

### Confirmation

Check that both projection declarations read the roadmap assignments. Assign a story to two release entries and check that metamodel lint reports the conflict. In the dashboard, move the story between release entries and verify that the rendered grouping follows the new assignment.
