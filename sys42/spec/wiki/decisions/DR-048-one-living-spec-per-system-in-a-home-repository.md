---
id: DR-048
type: decision-record
title: One living spec per system, in a home repository
status: accepted
created: 2026-12-11
updated: 2026-12-12
sources: ["[[SRC-049-how-systems42-is-delivered-installed-into-a-repository]]"]
related: ["[[DR-047-systems42-installs-into-a-repository]]", "[[DT-001-living-spec]]", "[[DT-037-home-repository]]", "[[FR-053-name-the-code-repositories-a-spec-covers]]", "[[FR-054-name-the-code-repository-of-a-delivery]]"]
tags: [decision-record]
aliases: []
kind: architecture
decided: 2026-12-11
decision-makers: [Peter Gerstbach, Gernot Starke]
consulted: [Peter Hruschka]
informed: []
drivers: ["[[GOAL-004-spec-and-code-in-sync]]", "[[FR-029-implement-requirements]]", "[[FR-035-recover-requirements-and-architecture-from-existing-code]]"]
amends: []
superseded-by: []
---

# One living spec per system, in a home repository

> follows [[MADR]]

## Context and Problem Statement

Systems42 installs into a repository ([[DR-047-systems42-installs-into-a-repository|DR-047]]). A system often spans several repositories, for example a frontend, a backend and infrastructure. A [[DT-001-living-spec|living spec]] that covers the whole system is what sets Systems42 apart from tools that specify one change at a time. Where does the spec of a system with several repositories live?

## Decision Drivers

- Spec and code in one history ([[GOAL-004-spec-and-code-in-sync|GOAL-004]]).
- [[FR-029-implement-requirements|Implement]] and [[FR-035-recover-requirements-and-architecture-from-existing-code|Recover]] work on the code wherever it lives.
- Requirements, goals and decisions of one system are not split by repository.

## Considered Options

1. **One spec per repository.** Each repository specifies its own part.
2. **One spec per system, in a home repository** that may hold code too and lists the code repositories it covers.
3. **One spec per system, in a repository of its own** that holds no code, like the "Stores" of OpenSpec.

## Decision Outcome

Chosen option: **2, one spec per system in a [[DT-037-home-repository|home repository]]**, because a system's goals, quality requirements and decisions cut across its repositories, and a system with one repository needs nothing extra. Option 3 is a special case of option 2: a home repository without code.

The spec lists the code repositories it covers ([[FR-053-name-the-code-repositories-a-spec-covers|FR-053]]). Implement and Recover work on a code repository when a requirement or a building block names it. The agent needs a checkout of each.

### Consequences

- Good: one place for a system's requirements and architecture, however its code is split.
- Bad: a delivery in another repository is not in the spec's history. Delivery evidence must name the code repository when it is not the home repository ([[FR-054-name-the-code-repository-of-a-delivery|FR-054]]). Without that, an existing delivery means the home repository, so later support needs no migration.
- Bad: harness and agent need checkouts of several repositories in one session.

### Confirmation

Of the tools compared in the source, only OpenSpec supports several repositories officially. A user test of spec-kit with a spec repository implemented in the right code repository but created its branch only in the spec repository.

## More Information

Two systems that reference each other are a different case. systems42-dashboard is a system of its own with its own spec ([DR-005](https://github.com/systems42-org/systems42-dashboard/blob/main/sys42/spec/wiki/decisions/DR-005-the-dashboard-lives-in-its-own-repository.md) there). References between two wikis are [meta#47](https://github.com/systems42-org/systems42/issues/47).
