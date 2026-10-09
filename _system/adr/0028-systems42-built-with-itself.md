# ADR-0028: Systems42 is built with itself, in this repository

- **Status:** accepted
- **Date:** 2026-10-07
- **Related:** [[CON-003-systems42-is-built-with-systems42|CON-003]],
  [[ISS-006-separate-product-from-project-content|ISS-006]]

## Context
This repository (`systems42/meta`) started as a requirements wiki and is also
where the Systems42 product — templates, anchors, workflows, skills, dashboard,
packaged as the Starter Kit — is developed. A newcomer will ask why Systems42's
own requirements live in the same repository as the product template. The
alternative was a separate product repository plus a separate requirements
repository from the start.

## Decision
We build Systems42 with Systems42: its requirements are captured in this
repository's `wiki/`, and the product is a by-product of that process
(dogfooding). Product and project content share this repository **for now**;
they will be separated later, by a mechanism still to be chosen (ISS-006).

## Consequences
- Every product capability is exercised on a real project before it ships;
  requirements on the product (e.g. FR-001) arise from using it here.
- Product files and project content are mixed; until separation, product files
  (`_templates/`, `_system/anchors/`, `_system/workflows/`, skills, dashboard,
  `CLAUDE.md`) must stay free of Systems42-specific content, or it leaks into the
  Starter Kit.
- A later separation (submodule, subtree, export step or template repo) has a
  migration cost that grows with the repository.
