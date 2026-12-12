# How Systems42 is delivered: releases with a manifest

Note from 10 December 2026, written by Claude from a discussion with pgerstbach on 7 to 10 December. Split on 10 December from [delivery-install-into-repository.md](ingested/delivery-install-into-repository.md), which holds the context, the decision drivers and the install into a repository that this part builds on.

## Proposal

### 1. Releases with a manifest, and `meta` runs its own HEAD

- The method files in `meta` are the source.
- A **release** is a tagged snapshot of them, with a **manifest** that lists every installed file and its hash.
- `meta` **pins no release**. With a pin, every method change becomes edit, release, upgrade, and we lose trying a change in the same session. This is the compiler problem: a compiler can be built with an earlier release of itself, but its developers work on HEAD.
- **CI checks what users receive:** install the release into an empty repository and into an existing one, and upgrade a project from the previous release, keeping its pages and its `custom/conventions.md`.

The manifest also lets an upgrade remove skills that a release retired (today `sync` leaves them behind), gives `harvest` a baseline, and lets an upgrade detect local changes instead of overwriting them ([meta#84](https://github.com/systems42-org/meta/issues/84)). It takes over the job of the allow-list in `new-project.sh`.

### 2. The release sets the dashboard version

The dashboard reads the metamodel, so a project needs a dashboard release that can read its metamodel version. That pin stays, but it moves:

- **The kit release names the dashboard release** it was tested with. Projects stop pinning `dashboard_version` by hand. Since October, `meta` has had four commits only for pinning.
- **`meta` holds the version the next kit release ships.** The PR that changes the metamodel also raises it.
- **The dashboard repository runs its own HEAD** (`./dashboard.sh local`) instead of a pinned release of itself. Its CI tests against the metamodel of `meta` HEAD, as [CON-006](https://github.com/systems42-org/systems42-dashboard/blob/main/wiki/constraints/CON-006-the-dashboard-depends-on-the-metamodel-never-the-reverse.md) already requires.
- `./dashboard.sh local` can point to a checkout next to the project (e.g. `../systems42-dashboard`), so an unreleased dashboard can be tried in `meta`. Today `local` works only inside the dashboard repository.

**DR-005 stays.** [DR-005](https://github.com/systems42-org/systems42-dashboard/blob/main/wiki/decisions/DR-005-the-dashboard-lives-in-its-own-repository.md) (the dashboard lives in its own repository) was checked against the proposal on 8 December. Its reasons still hold:

- Requirements and code belong together. Moving only the dashboard's wiki back into `meta` would separate them again, the option DR-005 rejected.
- Merging the wikis collides IDs: the dashboard wiki has 74 FRs and about 200 pages, `meta` has 42 FRs.
- Separate repositories enforce the one-way dependency of [CON-006](https://github.com/systems42-org/systems42-dashboard/blob/main/wiki/constraints/CON-006-the-dashboard-depends-on-the-metamodel-never-the-reverse.md). While the code lived in `meta`, it was broken ([ISS-005](https://github.com/systems42-org/systems42-dashboard/blob/main/wiki/issues/ISS-005-the-method-lint-imports-dashboard-code.md)).
- DR-005's own condition for reconsidering (a stable metamodel or maintainers of its own) is not met.

The effort of two PRs and a version step per cross-cutting change is a consequence DR-005 named. Point 2 lowers it without reversing DR-005. A count of cross-cutting PR pairs would show whether it ever outweighs the reasons.

### 3. Distribution

For go-live, the release is a download built by a GitHub Action, plus an install script, as agreed at the team meeting in Munich on 2026-11-30 ([meta#78](https://github.com/systems42-org/meta/issues/78), [meta#79](https://github.com/systems42-org/meta/issues/79)).

- An npm package can follow if users ask for one.
- No container image for the kit: it is a set of files. The dashboard has its own image.
- No harness plugin marketplace as the main channel: a plugin carries skills but not `sys42/`, and depends on one harness ([QR-002](../wiki/quality-requirements/QR-002-harness-independence.md)).

[DT-002](../wiki/domain-terms/DT-002-starter-kit.md) still says "distributed as a ZIP and via npm / npx" and needs updating.

## Open questions

1. **Command names:** what are `new`, `sync` and `harvest` called in the installer, and what does `harvest` become once a project has a manifest? It could be a diff against the installed release.

## What this needs

- A decision record that replaces [DR-031](../wiki/decisions/DR-031-product-export-via-allow-list-script.md): export by allow-list becomes a release with a manifest.
- Requirements for upgrading.
- An update of [DT-002](../wiki/domain-terms/DT-002-starter-kit.md).

## Related

- [meta#193](https://github.com/systems42-org/meta/issues/193): rename `meta` to `systems42`. Independent, but the release and the install script should use the final name.
