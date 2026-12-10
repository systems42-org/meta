# How Systems42 is delivered: spec changes travel with the code

Note from 10 December 2026, written by Claude from a discussion with pgerstbach on 7 to 10 December. Split on 10 December from [delivery-install-into-repository.md](delivery-install-into-repository.md), which holds the context and the decision drivers. Once Systems42 installs into code repositories, its spec lives where `main` is often protected.

## Proposal

Committing drafts to `main` does not work in repositories with branch protection. Spec changes go in the same branch and PR as the code they belong to. A capture without code uses a short-lived branch, or commits directly where `main` is not protected. `status` stays the maturity signal, and promotion to `accepted` stays a human decision.

This changes the commit policy in [AGENTS.md](../AGENTS.md) and the working agreements in [CON-003](../wiki/constraints/CON-003-systems42-is-built-with-systems42.md), for `meta` too.

## What this needs

- A decision record for the commit policy.
