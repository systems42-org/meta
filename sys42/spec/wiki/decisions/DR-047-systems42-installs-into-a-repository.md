---
id: DR-047
type: decision-record
title: Systems42 installs into a repository
status: accepted
created: 2026-12-11
updated: 2026-12-12
sources: ["[[SRC-049-how-systems42-is-delivered-installed-into-a-repository]]"]
related: ["[[DR-048-one-living-spec-per-system-in-a-home-repository]]", "[[DR-049-systems42-lives-in-one-visible-sys42-folder-with-method-spec]]", "[[DR-031-product-export-via-allow-list-script]]", "[[DT-002-starter-kit]]", "[[FR-050-install-systems42-into-a-repository]]"]
tags: [decision-record]
aliases: []
kind: architecture
decided: 2026-12-11
decision-makers: [Peter Gerstbach, Gernot Starke]
consulted: [Peter Hruschka]
informed: []
drivers: ["[[GOAL-004-spec-and-code-in-sync]]", "[[GOAL-005-fast-adoption]]", "[[QR-002-harness-independence]]", "[[FR-029-implement-requirements]]", "[[FR-035-recover-requirements-and-architecture-from-existing-code]]"]
amends: []
superseded-by: []
---

# Systems42 installs into a repository

> follows [[MADR]]

## Context and Problem Statement

A Systems42 wiki owns its repository: `new-project.sh new` creates one ([[DR-031-product-export-via-allow-list-script|DR-031]]). The loops already assume more. [[FR-029-implement-requirements|Implement]] ends in a pull request against code, [[FR-035-recover-requirements-and-architecture-from-existing-code|Recover]] starts from an existing codebase, and [[GOAL-004-spec-and-code-in-sync|GOAL-004]] measures spec and code changes in one history. A wiki that owns its repository delivers none of them unless the code moves into the wiki, and no team moves its code into Systems42's folder structure.

spec-kit, GSD, OpenSpec and BMAD install into the repository where the code lives. How is Systems42 delivered, and where does it live in a user's repositories?

## Decision Drivers

- Spec and code in one history ([[GOAL-004-spec-and-code-in-sync|GOAL-004]]).
- Fast adoption ([[GOAL-005-fast-adoption|GOAL-005]]): installing into the repository a team already has is faster than starting a new one.
- Harness independence ([[QR-002-harness-independence|QR-002]]).
- Systems42 is built with Systems42 ([[CON-003-systems42-is-built-with-systems42|CON-003]]).
- People who are not developers ([[STK-001-business-analysts|business analysts]], [[STK-003-product-owners|product owners]], [[STK-010-people-new-to-code|people new to code]]) can still work with the living spec.

## Considered Options

1. **The wiki owns its repository**, as today. Code lives elsewhere or moves into the wiki.
2. **Systems42 installs into a repository**, empty or existing. A standalone wiki is an install into an empty repository.
3. **Two modes**: a standalone wiki as today, and an install into a code repository next to it.

## Decision Outcome

Chosen option: **2, Systems42 installs into a repository**, because it serves Implement, Recover and [[GOAL-004-spec-and-code-in-sync|GOAL-004]] in the repository where the code already lives, and one way to install needs one installer and one set of tests. Option 3 keeps both and doubles the paths to build, test and document.

An installer installs into any repository and upgrades an install to another release. Where the files go is [[DR-049-systems42-lives-in-one-visible-sys42-folder-with-method-spec|DR-049]]. A system's spec may cover several repositories: [[DR-048-one-living-spec-per-system-in-a-home-repository|DR-048]].

### Consequences

- Good: Implement and Recover work in the repository that holds the code.
- Good: a workshop and a team with an existing codebase start the same way ([[FR-051-install-systems42-into-an-empty-repository|FR-051]], [[FR-052-install-systems42-into-an-existing-repository-without-changi|FR-052]]).
- Bad: the installer must leave a repository's own files alone and detect conflicts, which `new` never had to do.
- Bad: `git clone` of a Systems42 repository is no longer the install; an installer step is ([[DR-049-systems42-lives-in-one-visible-sys42-folder-with-method-spec|DR-049]] amends [[DR-037-agents-md-and-agents-skills-as-canonical-locations|DR-037]]).
- Bad: spec changes enter code repositories, where `main` is often protected. The commit policy in `AGENTS.md` assumes drafts go to `main`.
- `meta`, systems42-dashboard and isaqb-atrium move to the new layout, `meta` in the same change as its rename to `systems42` ([meta#193](https://github.com/systems42-org/systems42/issues/193)).

## More Information

How a release is built and an upgrade knows its files is still [[DR-031-product-export-via-allow-list-script|DR-031]]. Distribution for go-live is a release download plus an install script ([meta#78](https://github.com/systems42-org/systems42/issues/78), [meta#79](https://github.com/systems42-org/systems42/issues/79)).
