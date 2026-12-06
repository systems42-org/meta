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

The [[projection.story-map|story map]] groups stories by the `release` field on each requirement page. R5 (Roadmap) introduces a place to plan what a release delivers, who is responsible, and when. Storing the same story assignment on both pages would give the team two places to update delivery scope.

## Considered Options

1. Keep release assignments on the stories. Existing views can keep reading `release`, and each requirement shows its assignment directly. Moving several stories means editing each story page.
2. Record release assignments on the roadmap entries. Product owners can move scope by editing the release entries. Existing assignments need a migration, and the story map must read the roadmap links.

## Decision Outcome

Choose **roadmap entries** as the source for release assignments. Product owners can change what a release delivers by editing its roadmap entry. The story map derives release rows from those assignments. This amends the source of release grouping in [[DR-018-projections-from-typed-edges|the projection decision]].

### Consequences

- Moving work between releases changes the roadmap entries. Stories retain their own requirement content.
- Existing projects need a one-time migration from named legacy `release` values. [[FR-048-record-roadmap-entries|The roadmap story]] specifies how missing release entries and unplanned stories are handled.

### Confirmation

Move a story between two release entries and check that the story map places it in the new release row. Assign the story to both releases and check that Systems42 reports the conflict.
