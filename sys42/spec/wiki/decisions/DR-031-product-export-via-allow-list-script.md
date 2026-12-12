---
id: DR-031
type: decision-record
title: "Product and project content are separated by an export script over an explicit allow-list"
status: accepted
created: 2026-10-10
updated: 2026-12-12
sources: []
related: ["[[DR-028-systems42-built-with-itself]]", "[[ISS-006-separate-product-from-project-content]]", "[[CON-003-systems42-is-built-with-systems42]]", "[[DR-041-no-operations-log]]"]
tags: [decision-record]
aliases: [ADR-0031]
kind: architecture
decided: 2026-10-10
decision-makers: []
consulted: []
informed: []
amends: []
superseded-by: []
---

# Product and project content are separated by an export script over an explicit allow-list

> follows [[MADR]] · migrated from `_system/adr/0031-product-export-via-allow-list-script.md` (ADR-0031) on 2026-10-17

**Status note (as an ADR):** amended 2026-10-11 (`CHANGELOG.md` added to the product files, `.obsidian/` to the merged directories)

## Context and Problem Statement
[[DR-028-systems42-built-with-itself|DR-028]] decided that Systems42 is built
with itself in this repository, and deferred *how* the product (templates,
anchors, workflows, skills, dashboard, schema) would ever be separated from the
project content (this wiki's own pages, sources, log, index, identity).
[[ISS-006-separate-product-from-project-content|ISS-006]] listed four options:
git submodule, git subtree, an export step, a template repository.

The first real-world validation project made the question concrete: a fresh
wiki was needed *now*, carrying the method but none of Systems42's own
requirements, and method fixes discovered there had to flow back here and
forward again without hand-copying.

Submodule and subtree both force a repository split first, and both make the
product boundary a git concern that every contributor has to understand. A
GitHub template repository gives a one-shot copy with no way to pull method
updates later. The export step is the only option that keeps one repository,
makes the boundary explicit *and* testable, and supports both directions of
the validation loop.

## Considered Options

Not recorded at the time.

## Decision Outcome
We will separate product from project content with a script,
`_system/scripts/new-project.sh`, driven by the `new-project` skill:

1. **The product is an explicit allow-list** at the top of the script:
   `CLAUDE.md`, `README.md`, `CHANGELOG.md`, `Makefile`, `dashboard.sh`, `.gitignore`,
   `_system/README.md`; the mirrored directories `_templates/`,
   `_system/anchors/`, `_system/workflows/`, `_system/scripts/`,
   `raw/examples/`; the merged directories `docs/` (minus
   `docs/superpowers/`), `.claude/skills/` and `.obsidian/` (minus workspace
   state); and `_system/adr/` on creation
   only. Everything else is project content and is never copied.

   > Amended 2026-11-19: `_system/apps/` left the allow-list when the
   > dashboard code moved to [systems42-dashboard](https://github.com/systems42-org/systems42-dashboard). A project
   > runs the published dashboard image at the `dashboard_version`
   > pinned in `_system/wiki.yaml`.

   > Amended 2026-12-12 by [[DR-049-systems42-lives-in-one-visible-sys42-folder-with-method-spec|DR-049]]:
   > the method ships as one folder, `sys42/method/`, mirrored on sync; the
   > merged paths are `.agents/skills/`, `.claude/skills/` and
   > `sys42/.obsidian/`; single files are `CLAUDE.md` and the READMEs in
   > `sys42/custom/stereotypes/` and `sys42/custom/templates/`. The project's configuration is `sys42/sys42.yaml`, its
   > spec `sys42/spec/`. The script is `sys42/method/scripts/new-project.sh`,
   > its test `maintainer/test-new-project.sh`, which never ships.
2. **`new`** creates a fresh wiki from the allow-list, resets `wiki/`, `raw/`,
   `_system/wiki.yaml`, `_system/index.md` and `_system/log.md`, and makes an
   initial commit. All ADRs are inherited as schema history, because
   `CLAUDE.md` cites them by number; the new project numbers its own from the
   next free number.

   > Amended 2026-12-01 by [[DR-041-no-operations-log|DR-041]]: there is no
   > operations log, so `new` no longer creates `_system/log.md`.
3. **`sync`** refreshes the mirrored and merged paths in an existing project.
   It never touches project content, keeps skills and docs the project added,
   and does not sync ADRs: from creation on, the project owns its decision
   history, and `sync` only reports ADRs present here and absent there.
4. **The allow-list is tested** by `_system/scripts/test-new-project.sh`.
   Widening it is an amendment to this ADR, not a quick edit.
5. **Method files are read-only in spawned projects.** Fixes go into this
   repository and reach the project via `sync`; findings about the method
   travel back as sources in this repository's `raw/` inbox.

This resolves ISS-006 with its option 3.

### Consequences
- One repository, no submodule or subtree workflow to learn; the boundary is
  readable in twenty lines of bash and enforced by a test.
- The boundary is enforced at export time only. Product files can still
  acquire Systems42-specific content between exports; the test catches
  shipped project *pages*, not project-flavoured *prose* in product files.
  [[ISS-018-several-adrs-are-requirements-in-disguise|ISS-018]] is the
  current instance of that risk and is addressed in this repository, not
  filtered by the script.
- `sync` overwrites method files in the target. A project that edited them
  locally loses those edits, by design.
- Inherited ADRs and a project's own ADRs share one number sequence, so a
  later method ADR written here may collide with a project ADR there. The
  gap report makes the collision visible; porting stays a human decision.
- Every Systems42 instance carries the script, so a customised wiki can spawn
  another in its own image, not only from this repository.

## Amendment (2026-10-12, ADR takeover limited to 0001–0003)

§2 said a new project inherits *all* ADRs as schema history. In practice the
bulk of this repository's decisions concern this repository — its dashboard,
its own capture history, naming of its loops — and carrying thirty of them
into a fresh project buried the three that define the method. **A new
project now inherits only the Nygard template and [[DR-001-record-architecture-decisions|DR-001]] (record
decisions), [[DR-002-content-type-taxonomy|DR-002]] (content-type taxonomy) and [[DR-003-issues-as-meta-type|DR-003]] (issues as a meta
type).** Its own decisions start at [[DR-004-semantic-anchors|DR-004]].

Consequences:

- Numbers diverge from [[DR-004-semantic-anchors|DR-004]] on: a project's 0004 is not this
  repository's 0004. ADR numbers cited in `CLAUDE.md`, templates and
  workflows refer to this repository; a spawned project reads them as
  pointers into the Systems42 method, not into its own `_system/adr/`.
- `sync` still never touches ADRs; its gap report shrinks to a count with a
  hint how to list the difference, since a long gap is now the normal state.
- The takeover rule is stated where a new project's reader meets it: the
  dashboard help page, the root README, the system README, the getting-started
  guide, the `new-project` skill and the creation entry in the project's log.

Tested by `_system/scripts/test-new-project.sh`.

## Amendment (2026-10-12, `harvest`: the way back)

§5 made method files read-only in spawned projects and routed findings back
as sources. That covers lessons, not files — and the first real project will
grow the method itself (arc42 content types, templates, dashboard code),
which only works against real content, in the project. Without tooling that
work comes back by hand from a dozen files or not at all.

**`new-project.sh harvest <project>`** reverses the allow-list: it diffs the
product paths of the project against this repository into a patch with `a/`
`b/` prefixes (added files via `/dev/null`) that `git apply` applies here,
and prints what a patch cannot carry — `wiki/` folders the project has and
this repository lacks, and the project's own ADRs with this repository's next
free number. It never writes into this repository beyond the patch file
(git-ignored); review, apply, ADR and PR stay human steps, and `sync`
afterwards makes both sides equal again. Discipline on the project side:
method work in its own commits, prefixed `method:`.

§5 now reads: method files are read-only in a spawned project *except as
deliberate method work, which comes back through `harvest`*; findings that
are not files still travel as sources. Tested by
`_system/scripts/test-new-project.sh`.
