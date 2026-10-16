# Implement — deliverables declare what they realise

*Draft loop definition, one of several alternatives. Status: proposal, not agreed.*
*Date: 16.10.2026*

---

## Why

Systems42 has three loops that work on the spec: capture fills it, inspect
checks it, clarify settles its issues. Nothing turns requirements into the
product itself — skills, workflows, templates, scripts, dashboard code — and
nothing records which product file exists because of which requirement. The
only trace today is an ad-hoc note on FR-011 (`tags: [implemented]` plus a
`> [!done] Implemented` callout), written by hand and never checked again.

GOAL-004 asks for spec and code in sync, measured as a spec-first ratio. To
measure that, and to see what goes stale when a requirement changes, there
has to be a link from the product to the requirements.

This approach makes that link as small as possible:

- **There is no record per implementation run.** No new page, no run ID.
- **Every deliverable says in itself which requirements it realises**, with a
  short fingerprint of the requirement text it was built against:
  `realizes: systems42/FR-011@3f9a1c2e`.
- **A script scans the repository and computes the trace**: which
  requirements are declared as realised, by which files, which declarations
  are outdated (the requirement text changed since), and which product files
  declare nothing.

The trace is a projection of typed edges, the same pattern as ADR-0018. The
edge lives once, on the more specific side (the deliverable points at the
requirement), and the reverse view (the requirement and its files) is
generated. The requirement page is never edited to say "implemented", and
`status` stays what it is: maturity of the requirement text.

---

## The loop

Triggered by a human who wants one or more requirements built.

1. **Human picks items.** `/implement FR-011 FR-013`, or a use case, an EARS
   requirement, a prose requirement, a quality requirement, a constraint. An
   epic or feature is expanded into its child stories (via `parent:`); the
   human confirms the list.
2. **AI shows the current state** of each item, computed by the scanner:
   not declared anywhere / planned (an approved plan in the log, not yet
   delivered) / partly declared / declared and current / declared but stale.
   It warns when another plan for the same item is already open.
3. **AI plans.** In chat, per item and per acceptance criterion:
   - which files are created, changed or deleted;
   - the exact `realizes:` line each file will carry, with the fingerprint
     taken *now* (`trace.py stamp FR-011`);
   - how each criterion will be checked (an existing or new test, a command,
     a manual check by the human);
   - which criteria are *not* in this run (partial delivery).
4. **Human approves the plan** — or edits it, or stops. Nothing is written
   before this.
5. **AI records the approved plan** as one entry in `_system/log.md`
   (`## [2026-10-20] implement-plan | FR-011, FR-013`), and commits only that
   entry to `main`. This is the one place the plan lives (see Traceability
   model). Then it opens a branch, e.g. `implement/fr-011`.
6. **AI implements.** Every touched or created deliverable gets its
   `realizes:` lines in the **same commit** as the code they describe, using
   the fingerprint from the plan, not a fresh one.
7. **AI checks the acceptance criteria.** It runs the tests and commands
   named in the plan and writes down, per criterion: pass / fail / not built,
   and the evidence (test name, command and an output excerpt, or "manual,
   human to confirm"). It runs `trace.py check --against main`:
   every declaration resolves, every fingerprint is current against the
   requirement text on `main`, and no declaration that `main` has disappeared
   unless the plan said so.
8. **AI links the result back.** The declarations *are* the link; no wiki
   page is edited. The AI appends a second log entry,
   `## [2026-10-21] implement | FR-011, FR-013 (PR #31)`, with the files, the
   declarations and the per-criterion evidence. The same text is the PR
   description.
9. **Delivery via PR.** All deliverables are product files (`.claude/`,
   `_templates/`, `_system/`, `CLAUDE.md`), so the commit policy already says
   PR. The human reviews the diff — code and declaration lines side by side —
   and merges. The AI never merges.
10. **After merge** the trace on `main` shows the items as declared, without
    any further write. A run that is given up gets an
    `implement-abandoned` log entry, so it stops showing as planned.

The loop never changes `status` and never promotes anything. A requirement
can be `draft` and fully declared at the same time; the team decided on
12.10.2026 that all content stays `draft` for now, and nothing here depends on
`status` except one warning (a declaration pointing at a `deprecated`
requirement).

---

## Traceability model

### The declaration

One line, in the deliverable's own comment syntax, anywhere in the file:

```
# realizes: systems42/FR-011@3f9a1c2e systems42/QR-001@77d0e2b1[ac1,ac3]
```

| Part | Meaning |
|------|---------|
| `systems42/` | namespace of the vault whose requirement this is. Default: slug of `system_name` in `_system/wiki.yaml`; overridable with one optional key `trace_key:`. Needed because product files are exported (scenario 14). |
| `FR-011` | link target of the requirement: its `id:`, an entry in its `aliases:`, or its filename stem. The scanner accepts all three, so a later ID scheme (FR-020) or no IDs at all (ISS-017 option 5) still resolves. |
| `@3f9a1c2e` | fingerprint: the first 8 hex digits of sha256 over the requirement's normalised normative text (below). |
| `[ac1,ac3]` | optional: only these acceptance criteria are realised by this file. Absent = the whole requirement. |

A file that serves several requirements carries several entries, on one or
more lines. A declaration placed next to a function rather than in the header
is allowed and reads as "this part of the file" — the scanner does not
distinguish; it is a hint for humans.

Optional, same grammar, in test files only: `verifies: systems42/FR-011@3f9a1c2e[ac1]`.
The scanner only lists it; it does not run tests.

Deliberate non-requirement files: `realizes: none — vendored library` (keeps
them off the orphan list, scenario 15).

### Where the line goes

| Deliverable | Carrier |
|-------------|---------|
| Python, shell, YAML, Dockerfile, Makefile, `requirements.txt` | `# realizes: …` |
| Markdown: skills (`SKILL.md`), workflows, anchors, docs, `README`, `help.md` | `<!-- realizes: … -->` directly after the frontmatter or the title |
| Jinja/HTML templates of the dashboard | `{# realizes: … #}` |
| CSS, JS | `/* realizes: … */` |
| Files that cannot carry a comment (JSON, PNG, vendored code), wiki templates in `_templates/` (their comments would be copied into every captured page), and files whose text is loaded into the model's context where the line would be noise (`CLAUDE.md`, optionally `SKILL.md`) | one **sidecar** file `_system/realizes.txt`: one line per file, `<path> realizes: …` |

The sidecar bends the principle ("the deliverable says it itself"), but only
for files that cannot. It is project content, not on the export allow-list
(ADR-0031), so `sync` never overwrites it in a spawned project.

### The fingerprint

Computed by `trace.py` from the requirement page, deterministically:

1. Drop the frontmatter (priority, release, parent, status changes are not
   behaviour changes).
2. Drop the H1 title line, the `## Hierarchy` and `## History` sections, every
   callout block (`> [!note]`, `> [!assumption]`, `> [!done]` …) and every
   `> follows [[…]]` line.
3. Replace wikilinks by their display text; display text that is itself an
   ID (`[[FR-010-…|FR-010]]`) becomes the placeholder `#ref`, so renumbering
   another page does not change this page's fingerprint.
4. Remove `*` emphasis, collapse whitespace.
5. sha256, first 8 hex digits.

What is left is the story sentence, the body (problem, behaviour, scope) and
the acceptance criteria — or the main flow and extensions of a use case, or
the EARS sentence, or the prose and its criteria. Editing open points does
not make anything stale; adding a criterion does.

The rule is fixed by the ADR. Changing it later changes every fingerprint and
means one mechanical re-stamp of the whole repository.

### The scanner — `_system/scripts/trace.py`

Scans every file outside `wiki/`, `raw/`, `.git/`, virtualenvs and caches,
plus `_system/realizes.txt`; reads every page in `wiki/` for `id`, `aliases`,
`status`, `parent` and the normalised text; reads `_system/log.md` for
`implement-plan` / `implement` / `implement-abandoned` / `implement-reverted`
entries. No git needed for any of this.

States per **declaration**: `current` · `stale` (fingerprint differs) ·
`retired-id` (resolved via `aliases:`) · `ambiguous` (two pages carry the ID;
the fingerprint usually tells which one was meant) · `unresolved` (no page) ·
`deprecated-target` · `foreign` (other namespace).

States per **requirement**: `none` · `planned` (open plan in the log, nothing
declared) · `partial` (only some `ac` declared, union over all files) ·
`declared` · `stale` (at least one stale declaration) · `declared-by-children`
(feature/epic whose stories are all declared — features themselves usually
carry no declarations).

States per **product file**: `declares` · `none` (explicit) · `orphan`.

Commands (thin `make trace` wrapper):

- `trace.py` — summary table; `trace.py FR-011` — one requirement, its files,
  lines, fingerprints, planned runs.
- `trace.py stamp FR-011` — prints the current fingerprint (used while planning
  and re-stamping).
- `trace.py check [--against main]` — exit code ≠ 0 on stale, unresolved or
  lost declarations. `--against` reads the requirement pages and the previous
  declarations from that git ref; without git it compares with the working
  tree only.
- `trace.py diff FR-011` — walks the git history of the requirement page to
  the version whose fingerprint matches the stale declaration and shows the
  text diff. Needs git.
- `trace.py retarget OLD NEW` — rewrites declarations from one requirement to
  another (merge, move, renumber), and re-stamps them.
- `trace.py --md` — writes `_system/trace.md` (git-ignored) for Obsidian.

### Planned versus implemented

- **Implemented** = declared, computed from the files. Nothing stores it.
- **Planned** = an `implement-plan` entry in `_system/log.md` with no later
  `implement` or `implement-abandoned` entry for the same items. The log is
  already append-only and greppable by `## [date] op | subject`; this adds
  three op names, not a new type.
- The plan text itself lives in that log entry (and later in the PR body).
  That is the honest answer to "where does the plan live when there is no
  record": in the log, which is a narrative, not a typed unit. The scanner
  only reads the header line and the item list; the plan body is for humans.

### History

The declarations show only the present. History comes from:

- `_system/log.md` — every plan, delivery, abandon and revert, with the file
  list and the evidence;
- git — `git log -S 'systems42/FR-011@'` lists every commit that added, changed
  or removed a declaration of FR-011; `git blame` on a declaration line shows
  when and in which PR it was stamped; the PR holds the review discussion.

Without git only the log remains, and it is only as good as the discipline of
writing it.

### Horizontal traceability — "what was changed because of FR-011"

- Now: the files that currently declare FR-011, with line numbers.
- Over time: the `implement` log entries naming FR-011 (files changed per run,
  including deleted ones) and the commits from `git log -S`.
- Not covered: changes made because of FR-011 that left no declaration (a
  helper function in a file declaring something else, a deleted file).

### Visibility in Obsidian

No Dataview, so nothing is rendered on the requirement page itself.

- **Terminal plugin**: `make trace` and `make trace ID=FR-011` print the state.
- **Generated report**: `make trace` also writes `_system/trace.md`
  (git-ignored, timestamped "generated, do not edit"), with wikilinks to the
  requirement pages, so it is clickable and the graph view connects it. It is
  generated output, which ADR-0018 convention 4 allows; it is stale until the
  next run.
- **Search**: Obsidian's search for `systems42/FR-011@` finds declarations in
  Markdown deliverables it indexes (`docs/`, `_system/workflows/`, anchors),
  but not in `.claude/` (Obsidian skips dot-folders), not in `.py`/`.js`
  files, and not for files declared in the sidecar unless one searches the
  sidecar itself.
- **No backlinks**: declarations are plain text, not wikilinks — on purpose,
  because they live in product files, outside the wiki, and must survive
  renames and export. So FR-011's backlinks pane shows nothing.

### Visibility on the dashboard

The dashboard mounts `wiki/`, `_system/adr`, `raw/sources` and config files —
not the deliverables, not `_system/log.md`, not `.git`. Stage 0 adds **one
read-only mount of the repository root** (`/repo:ro`) in `compose.yaml`; the
scanner is imported by `app.py` and runs per request (a few hundred files).
`.git` is inside that mount but never read, so the dashboard behaves the same
in a vault without git. (A `tmpfs` over `/repo/.git` can hide it if wanted.)

- On every FR, UC, QR and CON page: a **Realised by** panel next to the
  existing relations panel — state badge, files with line numbers,
  fingerprint, `ac` subset, tests that `verifies:` it, the open plan if any.
  The badge says **"declared"**, never "verified" or "done".
- A **`/trace` page**, reached via the home status strip
  ("Trace: 4 declared · 1 stale · 1 planned · 180 orphan files") and Cmd-K
  search: requirements by state, stale declarations, unresolved and foreign
  declarations, orphan files. No new catalog section, so ADR-0033 is untouched.
- The dashboard shows the checked-out working tree — usually `main`. Branch
  work is invisible until merged, except the plan, which is on `main` already.

---

## The 16 scenarios

Running example where useful: FR-011 "Configure what the dashboard shows",
realised by `_system/apps/dashboard/app.py`, `static/settings.js` and
`templates/base.html`, all declaring `systems42/FR-011@3f9a1c2e`.

### 1. A step or acceptance criterion is added

- **Human**: adds AC3 to FR-011 via capture or clarify ("the Configure dialog
  can reset to defaults"), commits to `main` as usual.
- **Effect**: FR-011's fingerprint becomes `9c1d…`. All three declarations
  turn `stale` without anyone touching them. Dashboard: FR-011 badge "stale —
  3 files built against an older text"; `/trace` lists them. Obsidian:
  `make trace` shows the same; `_system/trace.md` after the next run.
- **AI** (on `/implement FR-011`): `trace.py diff FR-011` finds the version of
  the page with fingerprint `3f9a1c2e` in git history and shows that AC3 was
  added. Plan: build AC3 in `app.py` and `settings.js`, re-check AC1–2,
  re-stamp all three files to `@9c1d…` — including `base.html`, which needs no
  code change. If AC3 is postponed, the plan re-stamps as `[ac1,ac2]` →
  `partial`.
- **Breaks**: without git there is no diff (the fingerprint is a hash, not a
  copy), so the AI re-checks every criterion. And a spec edit forces edits to
  product files (the re-stamp of `base.html`), each needing a PR.

### 2. An implemented use case is split into two, no behaviour change

- **Human**: splits UC-005 into UC-005 (main path) and UC-006 (the
  administration extension), via capture/clarify.
- **Effect**: UC-005's text changed → its declarations go `stale`. UC-006 is
  `none`. Dashboard and `make trace` say so.
- **AI** (`/implement UC-005 UC-006`): plan says "no code change; re-check
  both against the existing files; re-stamp". Files that realise the
  administration part get `UC-006@…`, the others keep `UC-005@…` re-stamped;
  some files get both. One PR, declaration lines only.
- **Breaks**: a pure readability change in the spec costs a PR full of
  product-file edits. Deciding which file realises which half is judgement,
  not computation; the AI can get it wrong (see 16).

### 3. An implemented requirement is no longer needed

- **Human**: sets FR-013 to `deprecated` (by PR, as the commit policy says),
  or deletes it.
- **Effect**: its declarations become `deprecated-target` (or `unresolved` if
  the page is gone). Dashboard: FR-013 "deprecated, still declared by 2
  files"; `/trace` lists them as removal candidates.
- **AI** (`/implement FR-013`, plan type "removal"): lists the code that
  exists only for FR-013 (delete) and code shared with other requirements
  (keep, drop only the FR-013 entry). Human approves; PR deletes code and
  declarations together.
- **Breaks**: code shared at function level is not visible to the scanner;
  only the AI's reading of the code tells what is FR-013-only. If the page was
  deleted, what FR-013 said survives only in git.

### 4. Refactoring or splitting a component

Assumes arc42 exists: building block "Dashboard" is split into "Dashboard"
and "Backlog views"; `app.py` is split into `app.py` and `backlog.py`.

- **AI / human**: whoever refactors moves the declaration lines with the code
  they describe. The rule is one sentence in the implement workflow and in
  `CLAUDE.md`: declarations travel with their code.
- **Check**: `trace.py check --against main` compares old and new
  declarations: "FR-012 moved from `app.py` to `backlog.py`" (fine),
  "FR-013 no longer declared anywhere" (fails). Requirement texts did not
  change, so nothing goes stale.
- **Spec side**: FR-005 links requirements to building blocks; after the
  split some requirements should point at "Backlog views". That is a capture
  or clarify task — the trace does not know building blocks. It could later
  cross-check if building blocks named their code paths (not in stage 0).
- **Breaks**: a refactor done outside the loop, without running `check`,
  silently drops declarations; the requirement falls to `none` on the
  dashboard — visible, but only if someone looks.

### 5. The vault is not under git

- **Works**: everything the scanner computes — declared, stale, partial,
  planned (from the log), orphans, foreign — reads only files. The dashboard
  is identical. Obsidian `make trace` is identical.
- **Changes**: delivery is not a PR; the AI shows the changed files and the
  evidence, the human reviews them in place, the log entry records it.
  `check --against` falls back to the working tree.
- **Lost**: history beyond the log, `trace.py diff` (scenario 1), lost-
  declaration detection against a previous state (scenario 4), the spec-first
  ratio (scenario 15), and any real revert (scenario 7).

### 6. Code changes outside the loop

A manual hotfix in `settings.js` breaks the "hidden sections stay hidden
after restart" criterion of FR-011; the requirement is unchanged.

- **Effect**: the declaration is still there, the fingerprint still matches —
  FR-011 shows `declared`, green. The trace cannot see behaviour.
- **Detection**: only a test that `verifies:` FR-011 AC2, run by someone or by
  CI (there is no CI in this repository today), or the next implement run on
  FR-011, which re-checks the criteria. The dashboard can show "declared,
  1 of 2 criteria have a verifying test" — a hint, not a check.
- **Variants**: if the hotfix deletes the declaration line, FR-011 drops to
  `partial` or `none` — a false alarm, but visible. If it adds new behaviour
  inside a file that declares something else, it is invisible (file-level
  granularity).
- **Breaks**: this is the approach's blind spot. A declaration is a claim; it
  stays true-looking through any code drift.

### 7. A merged change is reverted

`git revert` of PR #31.

- **Effect**: the revert removes the code and, because they were in the same
  commits, the declaration lines. The trace on `main` is right again with no
  extra step: FR-011 back to `none` (or to whatever older declarations
  existed). This is where the approach is strongest.
- **The log**: the revert also removes the `implement` log entry that came
  with the PR (append-only is broken by git, not by us), while the
  `implement-plan` entry, committed to `main` separately, stays. So FR-011
  shows `planned` — not falsely "implemented", but misleading. The rule:
  whoever reverts appends `implement-reverted | FR-011 (revert of PR #31)`;
  the implement skill offers to do it when asked to revert.
- **Partial revert** (one file only): its declarations go, the others stay →
  `partial` — correct.
- **Breaks**: if declarations were ever committed separately from their code,
  a revert of only the code leaves them behind. The same-commit rule is
  discipline, not enforced.

### 8. Partial delivery

- **Only some criteria**: the plan says "FR-011 AC1 now, AC2 later". Files
  declare `systems42/FR-011@3f9a1c2e[ac1]`. Scanner: `partial (1 of 2)`.
  Dashboard badge "partial 1/2"; the `implement-plan` entry is closed by the
  `implement` entry, which says "AC2 not built". A later run adds `[ac2]` to
  the same or another file; the union over files makes it `declared`.
- **Several PRs for one feature**: FR-010 (feature) carries no declarations;
  it becomes `declared-by-children` when all its stories are declared, and
  shows "3 of 5 stories declared" in between. Each PR is its own run with its
  own plan and log entries.
- **Breaks**: `ac` numbers are ordinals of the criteria list; they work for
  stories and prose requirements. Use cases (steps, extensions) and single
  EARS sentences have no such list, so partial there is a free label
  (`[main-1-4]`) the scanner shows but cannot count. Ordinals shift when a
  criterion is inserted, but then the fingerprint changes too, so the
  declaration goes stale and gets re-checked anyway.

### 9. The requirement is edited while its change is approved but not merged

Plan approved against `FR-011@3f9a1c2e`; while the branch is open, the human
edits FR-011 on `main` (fingerprint now `9c1d…`).

- **Before the PR**: step 7 runs `trace.py check --against main`, which reads
  FR-011 from `main` → mismatch. The AI stops and shows `trace.py diff FR-011`.
  Options for the human: re-plan (a new `implement-plan` entry superseding the
  old one) or deliver against the old text as planned — the declarations then
  keep `@3f9a1c2e` and show `stale` the moment they are merged, which is
  honest.
- **After the PR is open**: without CI, nothing re-runs the check; the
  reviewer sees it only if they run `make trace` on the merge result. After
  merge, `main` shows `stale` immediately.
- **No git**: branch and `main` are the same working tree; the edit shows up
  as a mismatch at the next check.
- **Breaks**: nothing silent — the fingerprint was taken at plan time, so the
  staleness can't be lost. The cost is only that a late edit may be noticed
  after merge rather than before.

### 10. Two parallel changes touch the same requirement or the same files

- **Same requirement**: session B wants `/implement FR-011` while session A's
  plan is open. If B's checkout has the `implement-plan` entry (it is on
  `main`), step 2 warns "already planned by run of 2026-10-20". If not pulled
  yet, both proceed.
- **Same files**: both branches change the header of `app.py`. Git reports a
  text conflict on the `realizes:` line — a real conflict, which is good; the
  resolution is the union of entries. If they stamped different fingerprints
  (one branch also edited FR-011), the merged `main` shows the older one as
  `stale`.
- **ID collisions (ISS-017)**: the trace itself creates no IDs — no run IDs,
  no record IDs — so it adds nothing to the collision problem. If both
  branches create a new `FR-030` and declare it, after merge `FR-030` resolves
  to two pages: the scanner marks the declarations `ambiguous` and the
  fingerprint tells which page each was built against ("FR-030@ab12… matches
  `FR-030-export-csv.md`"). After the human renumbers, `trace.py retarget`
  fixes the declarations.
- **Log**: both branches append to `_system/log.md` — the known text conflict,
  resolved by keeping both entries.
- **Breaks**: two plans for the same item on unsynchronised checkouts are not
  prevented, only noticed at merge.

### 11. Cross-cutting: one QR/CON across many files; one file serving many requirements

- **One QR in many files**: QR-001 (model independence) is "realised" by
  almost every skill and workflow. Declaring it in twenty files means twenty
  stale files on every QR-001 edit. Rule: declare a cross-cutting QR or CON
  **where it is enforced or checked** (a contract test, a lint, a review
  checklist, the one module that abstracts the model), not in every file that
  obeys it. CON-002 (open source) → `LICENSE` file and nothing else.
- **One file, many requirements**: `app.py` (3,000 lines) serves FR-010 to
  FR-013, ADR-driven routes, and more. It carries many entries; placing them
  next to the function that realises each keeps it readable. The scanner still
  treats them as file-level.
- **Dashboard**: the Realised-by panel for QR-001 lists the enforcing files;
  the `/trace` page can list "files with more than five declarations" as a
  smell.
- **Breaks**: file granularity. "Which part of `app.py` is FR-012" is a hint
  for humans, not something the trace computes; a QR whose enforcement is
  spread out has no good place for its declaration.

### 12. Two requirements are merged into one

FR-012 and FR-013 are merged into FR-012; FR-013 is deprecated or deleted.

- **Effect**: FR-012's text changed → its declarations `stale`; FR-013's →
  `deprecated-target`/`unresolved`.
- **AI** (`/implement FR-012`): plan "no new behaviour expected; retarget
  FR-013 to FR-012, re-check all criteria of the merged FR-012, re-stamp".
  `trace.py retarget FR-013 FR-012` does the mechanical part. One PR.
- **Breaks**: as in 2 — a spec reorganisation becomes a product-file PR, and
  between the spec edit and that PR the dashboard shows stale/unresolved for a
  change that altered no behaviour.

### 13. Re-parenting or re-numbering

- **Re-parenting** (a story moves under another feature, or another building
  block without a new ID): `parent:` is frontmatter and the Hierarchy section
  is excluded from the fingerprint → nothing goes stale. Correct: behaviour did
  not change. The `declared-by-children` projection follows the new parent
  automatically.
- **Move with a new ID** (FR-021: `FR-DASH-007` → `FR-TILE-001`, old ID kept in
  `aliases:`): declarations still name `FR-DASH-007`; the scanner resolves via
  the alias → `retired-id`, a yellow warning, not stale. Other pages that
  linked `[[FR-DASH-007|FR-DASH-007]]` keep their fingerprints, because ID-shaped
  link text is normalised to `#ref`. The FR-021 move script, once it exists,
  calls `trace.py retarget` in the same atomic step — which turns a spec move
  into a product-file edit, delivered by PR.
- **Scheme change** (FR-020, every FR and UC gets a block-scoped ID): one
  migration with a mapping file, `trace.py retarget --map ids.csv`, one PR.
  If ISS-017 ends with no IDs, declarations use the filename stem; the grammar
  already allows it.
- **Breaks**: if a move does not record the old ID as an alias, the
  declarations go `unresolved` until retargeted; the fingerprint then helps
  find the new page (same text, same hash).

### 14. Export to a new project

`make new TARGET=../foo` copies the product files — with their
`systems42/…` declarations.

- **In foo**: `make trace` uses foo's namespace; every `systems42/` entry is
  `foreign`: shown as, e.g., "inherited: 140 declarations against Systems42's
  requirements, not resolvable here", never as orphan or error. Foo's own
  requirements are all `none` — true, foo's product is not built. Foo's own
  deliverables (its app, the skills it adds) declare `foo/FR-001@…`. The
  sidecar `_system/realizes.txt` is project content and is not copied.
- **sync**: overwrites method files, declarations included — consistent with
  this repository.
- **harvest**: method work done in foo comes back without Systems42
  declarations (foo cannot stamp against requirements it does not have), and
  maybe with `foo/` entries. The reviewer drops those, and the work needs a
  retro run here to be declared.
- **ADR-0028**: this is a direct conflict. ADR-0028 says product files must
  stay free of Systems42-specific content; every declaration is a
  Systems42-specific reference that ships in the Starter Kit. The namespace
  makes them inert, and ADR-0031 already accepts that ADR numbers in
  `CLAUDE.md` point into this repository — the same kind of pointer. Still, it
  needs an explicit amendment.
  Stripping declarations on `new` was considered and rejected: `sync` and
  `harvest` diff the product paths, so every file would differ on every run.
- **Breaks**: the Starter Kit is visibly "dirty" with another project's
  trace, and the trace of harvested method work is lost on the way back.

### 15. Code with no requirement behind it; the spec-first ratio

- **Orphans**: `trace.py --orphans` lists every product file with no
  declaration and no `none` entry. Today that is nearly all of them (about 200
  tracked files outside `wiki/` and `raw/`); the dashboard shows the count on
  the home strip and the list on `/trace`. They are not errors. Vendored files,
  logos and fixtures get `realizes: none — <reason>` (in the sidecar for
  binaries). The rest are retro-declared over time (see Bootstrap) — or are
  evidence of missing requirements, which the human can capture.
- **GOAL-004 spec-first ratio** ("share of product changes that land in the
  spec before or together with the code"): computable from git. For every
  commit or PR touching product files, did it add or re-stamp a declaration
  whose fingerprint matches a requirement version present in that commit or
  earlier? Commits that change product files without touching any declaration
  count as "not spec-first". This is a later `trace.py ratio`, not stage 0.
- **No git**: only a snapshot — declared files ÷ product files. That is
  coverage, not the ratio.
- **Breaks**: a change inside an already-declared file counts as spec-backed
  even when it is unrelated to the declared requirement, so the ratio leans
  optimistic.

### 16. The AI claims "pass" wrongly

- **What the trace says**: a declaration says only "this file was built
  against this text". The scanner checks that the text still matches; it
  never checks behaviour. A wrong declaration looks exactly like a right one.
  That is why the dashboard says "declared", not "done" or "verified".
- **Where the evidence is**: in the `implement` log entry and the PR body —
  per criterion: pass/fail, how it was checked, an output excerpt, or
  "manual, human to confirm". The human sees it next to the diff before
  merging. After merge it is in the log, not next to the declaration.
- **How a wrong claim is noticed**: (a) at review, if the evidence is thin
  ("checked by reading the code") the reviewer asks for a test; (b) criteria
  with a `verifies:` test can be re-run any time, and the Realised-by panel
  shows which criteria have one and which rest on the AI's word; (c) the next
  implement run on the same requirement re-checks all criteria; (d) a human
  using the feature.
- **Trust level**: a declaration is as good as the review of the PR that
  added it. There is no independent re-verification in stage 0, and no CI.
- **Breaks**: nothing makes a wrong "pass" visible later except a test or a
  human. The trace makes false claims durable and green.

---

## Not in stage 0

- **CI**: running `trace.py check` and the dashboard tests on every PR. No CI
  exists in this repository; stage 0 runs `check` inside the loop only.
- **Code fingerprints**: also hashing the deliverable's content at delivery,
  to flag "file changed since it was declared" (scenario 6). Rejected for
  stage 0 as too noisy — every edit would need a re-stamp.
- **Spec-first ratio** (`trace.py ratio`, scenario 15).
- **Building-block cross-check**: building blocks naming their code paths, so
  the trace can flag "FR linked to block X but realised in block Y" (scenario
  4, FR-005, FR-008).
- **Automatic retarget inside the FR-021 move script** — FR-021 does not exist
  yet; until then `retarget` is run by hand.
- **Function-level regions** (start/end markers) instead of file-level
  declarations.
- **Branch views** on the dashboard.
- **A pre-commit hook** enforcing "declarations in the same commit as their
  code".
- **The planning skill (FR-008)**: architecture-aware placement of code; the
  stage-0 plan is free text in chat and in the log.

---

## Bootstrap

1. **Capture this source** (it is a loop definition, like Clarify): an
   activity model ACT-004 "Implement" and a story for the loop and the
   scanner, at `draft`. Grill-gated as usual.
2. **Build stage 0 by hand**, as one PR, since the loop cannot build itself:
   the ADR, `_system/scripts/trace.py` with its test, `.claude/skills/implement/SKILL.md`,
   `_system/workflows/implement.md`, a `make trace` target, a `.gitignore`
   line for `_system/trace.md`, and the `CLAUDE.md` lines (the loop, the
   declaration rule, the plan-entry commit). The new files already declare the
   new story — the first declarations in the repository. Log entry:
   `implement | <story> (bootstrap, by hand)`.
3. **Retro-declare FR-011**, the only requirement marked implemented today: a
   run with plan "no code change": find the files behind the Configure dialog
   and the hide list, check both criteria, declare. Then remove the ad-hoc
   `implemented` tag and `> [!done]` callout from FR-011 (a draft wiki edit,
   commit to `main`) — the state is now computed. Callouts are outside the
   fingerprint, so this edit does not make the fresh declarations stale.
4. **Dashboard** (one run): the read-only repo mount, the Realised-by panel,
   the `/trace` page — declaring the bootstrap story as its own first
   deliverable.
5. **First real run**: FR-007 / FR-006 (arc42 content types and templates) —
   a schema change, so a PR; the new templates declare via the sidecar.
6. **Orphans**: no big-bang retro pass. A file gets declared the next time a
   run touches it; `none` entries for vendored files and images in one small
   PR.

---

## Open questions

1. Does Claude Code ignore an HTML comment in `SKILL.md` gracefully, and does
   the line distract the model when the skill is loaded? If yes, skills move
   to the sidecar too, and the "in the file" principle weakens further.
2. Which sections count as normative per notation (story, use case, EARS,
   prose)? The exclusion list above is a guess based on the FR template.
3. Should acceptance criteria carry stable labels (`AC1`) in the requirement
   pages instead of ordinals? That would be a template change.
4. Is committing the `implement-plan` log entry straight to `main` (before
   the branch) acceptable under the commit policy, or should planned state
   stay invisible until the PR?
5. Namespace: slug of `system_name`, or an explicit `trace_key:` in
   `_system/wiki.yaml`? Renaming the system would otherwise orphan every
   declaration.
6. Does "realizes" fit constraints, which are respected rather than realised?
   One key for everything keeps stage 0 small.
7. Is the ADR-0028 amendment acceptable — declarations as allowed
   Systems42-specific content in product files?
8. Should CI be set up, so that `check` and `verifies:` tests run on every PR?
   Much of scenarios 6, 9 and 16 depends on it.

---

## Self-assessment

### What it adds

| Kind | Count | What |
|------|-------|------|
| New content types | **0** | — |
| New template fields (`_templates/`) | **0** | — |
| New keys outside templates | **3** | `realizes:` and `verifies:` (comment grammar in deliverables), optional `trace_key:` in `_system/wiki.yaml` |
| New files | 5 + 1 generated | `trace.py` (+ test), implement `SKILL.md`, `implement.md` workflow, `_system/realizes.txt` sidecar; `_system/trace.md` generated, git-ignored |
| New log ops | 4 | `implement-plan`, `implement`, `implement-abandoned`, `implement-reverted` |
| ADRs | **1 new + 1 amendment** | ADR "Deliverables declare what they realise" (grammar, fingerprint rule, sidecar, the plan in the log); amendment of ADR-0028 (declarations allowed in product files) |
| Other product changes | 3 | one read-only mount in `compose.yaml`; a dashboard panel and `/trace` page; `make trace` |

### Per scenario

| # | Scenario | How it is handled | Verdict |
|---|----------|-------------------|---------|
| 1 | AC added | Fingerprint changes → all declarations stale automatically; `trace.py diff` shows what changed (git); re-stamp, including untouched files | good detection; churn; no diff without git |
| 2 | UC split | Old UC stale, new UC `none`; re-check and re-stamp in one PR, no code change | works; spec move costs a product PR |
| 3 | Requirement dropped | `deprecated-target`/`unresolved`; removal run | works; shared code is judgement |
| 4 | Component refactor/split | Declarations travel with the code; `check --against main` reports moved/lost ones | works inside the loop; silent drop outside it |
| 5 | No git | All current-state trace works; history, diff, ratio, revert lost | mostly works |
| 6 | Code changes outside the loop | Invisible; declaration stays green; only `verifies:` tests or a re-run catch it | **weak** |
| 7 | Revert | Declarations leave with the code → trace correct by itself; log needs an `implement-reverted` entry | **strong** |
| 8 | Partial delivery | `[ac1]` subsets, union across files; features projected from children | works for AC lists; free labels for UC/EARS |
| 9 | Requirement edited mid-flight | Fingerprint from plan time; `check --against main` before PR; stale on merge at worst | works; no CI → may surface after merge |
| 10 | Parallel changes, ID collisions | No new IDs; same-line conflicts are real git conflicts; fingerprint disambiguates colliding IDs | good |
| 11 | Cross-cutting | Declare where enforced; many entries per file; file granularity | acceptable; coarse |
| 12 | Requirements merged | Stale + unresolved; `retarget`, re-check, re-stamp | works; spec move costs a product PR |
| 13 | Re-parent / renumber | Re-parent: nothing stale. Renumber: alias resolution, `#ref` normalisation, `retarget` | good |
| 14 | Export | Namespaced → `foreign` in the new project; harvested work loses its trace | works technically; conflicts with ADR-0028 |
| 15 | Orphans, spec-first ratio | Orphan list free; `none` entries; ratio needs git and is later | orphans good; ratio optimistic |
| 16 | Wrong "pass" | Evidence in log/PR only; dashboard says "declared"; `verifies:` tests as hints | **weak** — false claims stay green |

### Overall

| Question | Answer |
|----------|--------|
| Works without git? | **Mostly.** Declared/stale/partial/planned/orphan all work from files. Lost: history beyond the log, the diff of a stale requirement, lost-declaration checks against a previous state, real revert, PR delivery, the spec-first ratio. |
| Effort to build stage 0 | **Small.** About 1–1.5 days with the AI: `trace.py` ~250 lines + test, skill and workflow ~200 lines of Markdown, ADR, dashboard panel + page ~150 lines. Without the dashboard, about half a day. |
| Fit with the wiki's conventions | **Good on the wiki side, poor on the product side.** Follows ADR-0018 exactly (edge once on the specific side, view projected, nothing stored); leaves `status` alone; adds no content type and no ID, so no ISS-017 exposure; uses the existing log. Against it: declarations are plain IDs, not wikilinks (so no Obsidian backlinks); product files carry Systems42 references (ADR-0028); the sidecar and the plan-in-log are exceptions to "the deliverable says it itself". |
| Biggest weakness | **A declaration is a bare claim with nothing attached.** The trace knows *that* a file says it realises a text, not *whether* it does, *how* it was checked, or *when* and *why* it changed — plan, evidence and history live outside it, in the log and in git. So it stays green through code drift (6) and wrong passes (16), and every spec-only reorganisation (2, 12, 13) has to be paid for with edits to product files. |
