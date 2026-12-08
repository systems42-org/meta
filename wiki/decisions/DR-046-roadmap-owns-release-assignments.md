---
id: DR-046
type: decision-record
title: Roadmap owns release assignments
status: accepted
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

The [[projection.story-map|story map]] and [[projection.backlog-ranking|backlog ranking]] use the `release` field on requirement pages. R5 (Roadmap) introduces a place to plan what a release delivers, who is responsible, and when. Storing the same requirement assignment on both pages would give the team two places to update delivery scope.

## Considered Options

1. Keep release assignments on requirement pages. Existing views can keep reading `release`, and each requirement shows its assignment directly. Moving several requirements means editing each page. The field stores a single release for the whole page.
2. Record release assignments on the roadmap entries. Product owners can move scope by editing the release entries. Existing assignments need a migration. The story map and ranked backlog must read the roadmap links.

## Decision Outcome

Choose **roadmap entries** as the source for release assignments. Product owners can change what a release delivers by editing its roadmap entry. A release entry can assign any whole requirement at a level its stereotype declares directly implementable, including project-defined stereotypes. It can assign an identifiable part when the stereotype supports implementing it in slices. A Use Case main flow or an individual extension is an example. The story map and ranked backlog derive release grouping from those assignments. This amends the source of release grouping in [[DR-018-projections-from-typed-edges|the projection decision]].

### Consequences

- Moving work between releases changes the roadmap entries. Requirement pages retain their own content. Distinct, non-overlapping slices can be planned for different releases. Assigning a whole requirement also covers its slices for conflict checks.
- Existing projects need a one-time migration from named legacy `release` values. The `release` field is removed after successful migration. Legacy values refer to whole requirements. The migration reports any named release on a requirement at a non-implementable level before making changes. Work without a roadmap release assignment is unplanned. [[FR-048-record-roadmap-entries|The roadmap story]] specifies migration behavior.
- Meta defines the new projection inputs and checks the source data. The dashboard checks the rendered release grouping. A rendered view that includes a split requirement shows it under each assigned release with the applicable slices labelled.

### Confirmation

Check that both projection declarations read the roadmap assignments. Verify that a whole requirement declared implementable by a project-defined stereotype can be assigned to a release. Assign a use case’s main flow and one extension to separate releases and check that lint accepts the plan. Assign the whole use case to a third release and check that lint reports both overlaps. Check separately that lint reports a reference to a missing extension. In the dashboard, verify that the split use case appears in both planned releases with its slices labelled.
