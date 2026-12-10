# How Systems42 is delivered: installed into a repository

Note from 10 December 2026, written by Claude from a discussion with pgerstbach on 7 to 10 December, with the folder layout agreed on 10 December. It replaces the question of [meta#157](https://github.com/systems42-org/meta/issues/157) (how to split `meta`) and collects the proposal for a new issue. Not a decision record (see the end).

**Proposal.** Systems42 installs into a repository, the way speckit, GSD, OpenSpec and BMAD do. A standalone wiki is an install into an empty repository. A system has one living spec, which may cover several code repositories. A release is a snapshot of the method with a manifest, and `meta` itself runs its own HEAD.

## Context and problem

[meta#157](https://github.com/systems42-org/meta/issues/157) asked whether to move the Starter Kit out of `meta` into its own repository. The discussion there showed that the repository layout follows from a question nobody had settled: how does a user get Systems42, and where does it live?

Today the only answer is a wiki that owns its repository (`new-project.sh new`). Our own loops already assume more:

- The Implement loop ([sys42-implement](../.agents/skills/sys42-implement/SKILL.md)) ends in a PR against code.
- [FR-035](../wiki/functional-requirements/FR-035-recover-requirements-and-architecture-from-existing-code.md) (Recover) starts from an existing codebase.
- [GOAL-004](../wiki/goals/GOAL-004-spec-and-code-in-sync.md) measures spec and code changes in one history.

A wiki that owns its repository cannot deliver any of them unless the code moves into the wiki. systems42-dashboard did that (`_system/apps/dashboard`), but no team will move its code into our folder structure.

pgerstbach introduced Implement and Recover because the tools he used (speckit, GSD, OpenSpec, BMAD) are not "only" living requirements repositories. They install into the repository where the code lives.

**Question:** How is Systems42 delivered, and where does it live in a user's repositories?

## Decision drivers

- Spec and code in one history ([GOAL-004](../wiki/goals/GOAL-004-spec-and-code-in-sync.md)).
- Fast adoption ([GOAL-005](../wiki/goals/GOAL-005-fast-adoption.md)): installing into the repository a team already has is faster than starting a new one.
- Harness independence ([QR-002](../wiki/quality-requirements/QR-002-harness-independence.md)).
- Systems42 is built with Systems42 ([CON-003](../wiki/constraints/CON-003-systems42-is-built-with-systems42.md)), and trying a method change in `meta` stays possible in the same session.
- People who are not developers (business analysts, product owners, workshop participants) can still work with the living spec.

## Proposal

### 1. One way to install, from 1.0

The installer installs into any repository, empty or existing, and upgrades it to another release. There is no separate standalone mode: a wiki without code is an install into an empty repository.

Today's commands are `new` and `sync` in `new-project.sh`. Their names in the installer are open (see open questions).

### 2. One living spec per system, not one per repository

A system can span several repositories, for example a frontend, a backend and infrastructure. A living spec that covers the whole system is what sets Systems42 apart from tools that specify one change at a time. It cannot be split by repository.

- The living spec lives in one **home repository**, which may hold code too.
- Its config lists the **code repositories** it covers (e.g. `code-repos:`).
- Implement and Recover work on those repositories when an FR or a building block names one. The agent needs a checkout of each; harnesses already open several repositories in one session.
- A **delivery record stores repository and commit**, not only the commit. This goes into 1.0 even if Implement supports only the home repository at first, because adding it later means migrating every delivery record.

**Two systems that reference each other are a different case.** The dashboard is a system of its own, with its own stakeholders (operators, data protection officers, keyholder) and its own release line (image, wheel, Go binaries, macOS app). It keeps its own spec. References between the two wikis are [meta#47](https://github.com/systems42-org/meta/issues/47).

### 3. Releases with a manifest, and `meta` runs its own HEAD

- The method files in `meta` are the source.
- A **release** is a tagged snapshot of them, with a **manifest** that lists every installed file and its hash.
- `meta` **pins no release**. With a pin, every method change becomes edit, release, upgrade, and we lose trying a change in the same session. This is the compiler problem: a compiler can be built with an earlier release of itself, but its developers work on HEAD.
- **CI checks what users receive:** install the release into an empty repository and into an existing one, and upgrade a project from the previous release, keeping its pages and its `custom/conventions.md`.

The manifest also lets an upgrade remove skills that a release retired (today `sync` leaves them behind), gives `harvest` a baseline, and lets an upgrade detect local changes instead of overwriting them ([meta#84](https://github.com/systems42-org/meta/issues/84)). It takes over the job of the allow-list in `new-project.sh`.

### 4. The release sets the dashboard version

The dashboard reads the metamodel, so a project needs a dashboard release that can read its metamodel version. That pin stays, but it moves:

- **The kit release names the dashboard release** it was tested with. Projects stop pinning `dashboard_version` by hand. Since October, `meta` has had four commits only for pinning.
- **`meta` holds the version the next kit release ships.** The PR that changes the metamodel also raises it.
- **The dashboard repository runs its own HEAD** (`./dashboard.sh local`) instead of a pinned release of itself. Its CI tests against the metamodel of `meta` HEAD, as [CON-006](https://github.com/systems42-org/systems42-dashboard/blob/main/wiki/constraints/CON-006-the-dashboard-depends-on-the-metamodel-never-the-reverse.md) already requires.
- `./dashboard.sh local` can point to a checkout next to the project (e.g. `../systems42-dashboard`), so an unreleased dashboard can be tried in `meta`. Today `local` works only inside the dashboard repository.

**DR-005 stays.** [DR-005](https://github.com/systems42-org/systems42-dashboard/blob/main/wiki/decisions/DR-005-the-dashboard-lives-in-its-own-repository.md) (the dashboard lives in its own repository) was checked against this proposal on 8 December. Its reasons still hold:

- Requirements and code belong together. Moving only the dashboard's wiki back into `meta` would separate them again, the option DR-005 rejected.
- Merging the wikis collides IDs: the dashboard wiki has 74 FRs and about 200 pages, `meta` has 42 FRs.
- Separate repositories enforce the one-way dependency of [CON-006](https://github.com/systems42-org/systems42-dashboard/blob/main/wiki/constraints/CON-006-the-dashboard-depends-on-the-metamodel-never-the-reverse.md). While the code lived in `meta`, it was broken ([ISS-005](https://github.com/systems42-org/systems42-dashboard/blob/main/wiki/issues/ISS-005-the-method-lint-imports-dashboard-code.md)).
- DR-005's own condition for reconsidering (a stable metamodel or maintainers of its own) is not met.

The effort of two PRs and a version step per cross-cutting change is a consequence DR-005 named. Point 4 lowers it without reversing DR-005. A count of cross-cutting PR pairs would show whether it ever outweighs the reasons.

### 5. Everything in one visible `sys42/` folder: `method/` and `spec/`

Systems42 installs into one folder, `sys42/`, in the root of the repository. Inside it, the installer owns `method/` and the project owns everything else. Outside `sys42/`, Systems42 touches only the skills and a managed block in the project's own `AGENTS.md`, which it never replaces ([meta#142](https://github.com/systems42-org/meta/issues/142) moved project rules into `custom/conventions.md`). The skills already carry the `sys42-` prefix ([meta#192](https://github.com/systems42-org/meta/pull/192)).

**Example: a shop installed into its existing code repository.**

```text
shop/                             the existing code repository
├── AGENTS.md                     the project's file, with a managed block that points to sys42/method/AGENTS.md
├── CLAUDE.md                     imports AGENTS.md (Claude Code only)
├── .agents/skills/
│   ├── sys42-bootstrap/          installed, listed in the manifest
│   ├── sys42-capture/
│   ├── …                         one per loop
│   └── deploy/                   the project's own skill, untouched
├── .claude/skills/sys42-* → ../../.agents/skills/sys42-*
├── src/                          the project's code, untouched
├── package.json
└── sys42/                        the Obsidian vault
    ├── sys42.yaml                project config: system name, language, brand, code-repos (today's wiki.yaml and dashboard.yaml)
    ├── method/                   owned by the installer, replaced on upgrade
    │   ├── manifest.json         release, dashboard release, every installed file and its hash
    │   ├── AGENTS.md             the schema the managed block points to
    │   ├── CHANGELOG.md          the method's release notes
    │   ├── writing-style.md
    │   ├── anchors/
    │   ├── metamodel/
    │   ├── templates/
    │   ├── scripts/              new-page.py, metamodel-lint.py, dashboard launcher, …
    │   └── docs/
    ├── spec/                     owned by the project: the living spec
    │   ├── index.md
    │   ├── raw/
    │   │   ├── ingested/
    │   │   └── sources/
    │   └── wiki/
    │       ├── domain-terms/
    │       ├── goals/
    │       ├── functional-requirements/
    │       └── …                 one folder per type
    ├── custom/                   owned by the project: its own rules and variants
    │   ├── conventions.md
    │   ├── stereotypes/
    │   ├── templates/
    │   └── brand/
    └── .obsidian/                Obsidian's own settings
```

The rule for an upgrade is short: it writes `sys42/method/` and the files outside `sys42/` that the manifest lists, and nothing else. A local change to one of them is detected by its hash and reported, not overwritten ([meta#84](https://github.com/systems42-org/meta/issues/84)).

`custom/` sits next to `spec/`, not inside it, because it adapts the method rather than describing the system.

**In `meta`, `sys42/method/` is the source.** `meta` runs its own HEAD (point 3), so the folder the installer owns in a user project is where the method is written in `meta`. A release is built from it.

```text
meta/
├── AGENTS.md                     managed block, as in any project
├── .agents/skills/sys42-*/       the skills' source
├── sys42/
│   ├── sys42.yaml
│   ├── method/                   the method's source; a release is a snapshot of it
│   ├── spec/                     Systems42's own living spec (today's wiki/ and raw/)
│   └── custom/
├── tests/                        install and upgrade tests for the release (today's test-new-project.sh)
└── .github/workflows/release.yml builds the release and the manifest
```

Maintainer scripts that users do not need (`harvest`, the migrations, the release tests) live outside `sys42/method/`, so they are not shipped. That settles the first cleanup step of [meta#157](https://github.com/systems42-org/meta/issues/157).

**No hidden folders.** Tools hide a folder (`.git`, `.venv`) when people should not read it. The method is meant to be read: anchors, metamodel, templates, writing style. Hidden folders also cost:

- ripgrep and fd skip hidden files by default, so agents and people searching the repository miss the method.
- Obsidian does not index dot folders, so templates and anchors disappear from the vault.
- People new to code ([STK-010](../wiki/stakeholders/STK-010-people-new-to-code.md)) do not see them in Finder or Explorer.

The skills are the exception: harnesses read them only from `.agents/skills/` and `.claude/skills/`.

**`spec`, not `wiki`, for the content.** The folder holds `raw/` and `wiki/`, so `wiki` would name it after one of its parts. "Living spec" is the domain term for the whole ([DT-001](../wiki/domain-terms/DT-001-living-spec.md)). Inside `sys42/`, `spec/` does not collide with the RSpec tests that Ruby projects keep in a root `spec/` folder.

**One folder, not `sys42-method/` and `sys42-spec/` side by side**, for three reasons:

- One entry in the root of someone else's repository, and one path for linters, CI and code coverage to exclude.
- `sys42/` is the Obsidian vault and holds method and spec together. Wikilinks such as `[[MADR]]` resolve to the anchors. With two folders side by side, the vault would have to be the repository root, and Obsidian would index every other Markdown file in the code repository.
- Uninstalling is deleting `sys42/` plus the files the manifest lists outside it.

The cost is one folder level more in every path.

### 6. Spec changes travel with the code

Committing drafts to `main` does not work in repositories with branch protection. Spec changes go in the same branch and PR as the code they belong to. A capture without code uses a short-lived branch, or commits directly where `main` is not protected. `status` stays the maturity signal, and promotion to `accepted` stays a human decision.

This changes the commit policy in [AGENTS.md](../AGENTS.md) and the working agreements in [CON-003](../wiki/constraints/CON-003-systems42-is-built-with-systems42.md), for `meta` too.

### 7. Distribution

For go-live, the release is a download built by a GitHub Action, plus an install script, as agreed at the team meeting in Munich on 2026-11-30 ([meta#78](https://github.com/systems42-org/meta/issues/78), [meta#79](https://github.com/systems42-org/meta/issues/79)).

- An npm package can follow if users ask for one.
- No container image for the kit: it is a set of files. The dashboard has its own image.
- No harness plugin marketplace as the main channel: a plugin carries skills but not `sys42/`, and depends on one harness ([QR-002](../wiki/quality-requirements/QR-002-harness-independence.md)).

[DT-002](../wiki/domain-terms/DT-002-starter-kit.md) still says "distributed as a ZIP and via npm / npx" and needs updating.

## What other tools do with several repositories

Checked on 8 December 2026. The OpenSpec stores documentation, Speck, meta-router and MonoSpecs could not be fetched from the session, so the BMAD and GSD findings rest on search results, not on their documentation.

| Tool | Several repositories | How |
|---|---|---|
| OpenSpec | Yes, official, beta | "Stores": planning in a repository of its own, with the usual `openspec/` layout, shared by several code repositories. The README: "Cross-repo features — one change, one plan, even when the code lands in three repos". Also "Shared requirements": a platform team owns the specs, product teams read them. Whether `apply` works across repositories is not documented in the README. |
| spec-kit | Not official | One user test ([discussion #1119](https://github.com/github/spec-kit/discussions/1119)): spec-kit installed in a spec repository, four more repositories open in a VS Code workspace. The agent found the right code repository on its own and implemented there, but created a feature branch only in the spec repository. |
| BMAD | Not found | The community project meta-router states that BMAD assumes one project per repository. |
| GSD | Not found | Installs globally or per project. GSD 2 isolates work in worktrees, but does not coordinate repositories. |

Point 2 matches the OpenSpec model. The spec-kit test shows where it breaks without support in the tool: branches and delivery stay in the spec repository. The repository in the delivery record addresses that.

Sources: [OpenSpec README](https://raw.githubusercontent.com/Fission-AI/OpenSpec/main/README.md), [spec-kit discussion #1119](https://github.com/github/spec-kit/discussions/1119), [GSD](https://www.mintlify.com/gsd-build/get-shit-done), [GSD 2](https://github.com/kellenff/gsd-2).

## Open questions

1. **Code repositories without the spec:** does a repository listed in `code-repos:` get anything installed, for example a managed block in its `AGENTS.md` that points to the home repository, or nothing?
2. **Scope of 1.0:** does 1.0 ship installing into an existing repository, or only an install into an empty repository, with the layout already designed for existing ones (the `sys42/` folder, manifest, managed block, repository in delivery records)?
3. **Command names:** what are `new`, `sync` and `harvest` called in the installer, and what does `harvest` become once a project has a manifest? It could be a diff against the installed release.
4. **Migration:** how do `meta`, systems42-dashboard and isaqb-atrium move to the new layout? All three have their wiki at the repository root today, and every path in the skills and scripts (`_system/`, `wiki/`, `raw/`) changes.
5. **Users who are not developers:** how do business analysts and product owners work in a code repository with branch protection? The dashboard and Capture through an agent carry part of it. Is that enough?

## What this needs

- A decision record that replaces [DR-031](../wiki/decisions/DR-031-product-export-via-allow-list-script.md): export by allow-list becomes a release with a manifest.
- A decision record for the commit policy (point 6).
- Requirements for installing and upgrading, for `code-repos:` and for the repository in delivery records.
- An update of [DT-002](../wiki/domain-terms/DT-002-starter-kit.md).

## Related

- [meta#157](https://github.com/systems42-org/meta/issues/157): the question this note replaces. To be closed with a pointer to the new issue.
- [meta#193](https://github.com/systems42-org/meta/issues/193): rename `meta` to `systems42`. Independent, but the release and the install script should use the final name.
- [meta#191](https://github.com/systems42-org/meta/issues/191) and [meta#192](https://github.com/systems42-org/meta/pull/192): loop procedures in `sys42-` skills, merged on 8 December.
- [meta-directories-reworked.md](meta-directories-reworked.md): Hruschka's definitions of every directory in `meta`, with why each exists, from [meta#179](https://github.com/systems42-org/meta/pull/179). Capture both sources together: the `sys42/` layout should keep what those definitions say each folder is for. The same PR raised the question this note answers (ISS-024 there, never merged): "How do we plan to extract the starter kit from meta?"

## Why this is not a decision record

The note proposes several decisions and leaves the hardest open (points 2 and 3 for Gernot, the layout, the scope of 1.0). It goes to the team as an issue first. The decision records follow once the team agrees, as listed under "What this needs".
