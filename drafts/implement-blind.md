# Implement — the fourth loop (draft)

Implement is triggered by humans who want requirements turned into product
deliverables: Claude skills, workflows, templates, scripts, dashboard code.

1. Humans pick one or more requirements.
2. AI writes a plan and an implementation record.
3. Humans approve the plan.
4. AI implements, checks every acceptance criterion, and links the result back.
5. AI delivers by PR. Humans merge.

The trace is one new record per implement run, the **implementation record**
(`IMP-NNN`). It points to the requirements it realizes and lists the files it
changed. It also keeps a verbatim copy of the acceptance criteria it checked.
Requirement pages are not edited by Implement.

---

## Why

- Systems42 has three loops: capture, inspect and clarify. They all end in the
  wiki. Nothing turns a requirement into a deliverable, and nothing records
  afterwards which deliverable came from which requirement.
- The need already shows. FR-011 carries an ad-hoc `implemented` tag and a
  `> [!done] Implemented` callout. Nothing in the schema defines either, nothing
  checks them, and nothing tells whether FR-011 has changed since.
- GOAL-004 (spec and code in sync) has a metric, the spec-first ratio, that
  nobody can measure today. You cannot count which product changes landed with
  a requirement behind them.
- The next things to build are the arc42 schema (FR-006, FR-007) and later a
  planning skill (FR-008). We build Systems42 with itself (ADR-0028), so these
  should be built through a loop that leaves a trace, not by hand.
- Stage 0 is a simple skill, built by hand once and then used on itself.

## Approach chosen and why

**Chosen: one implementation record per run, as a new meta content type, with
the "implemented" state computed and never stored.**

- An `IMP-NNN` page in `wiki/implementations/` is written for every implement
  run. It holds the plan, the requirements it realizes, the files it changed,
  the acceptance check and the delivery (PR link).
- The edge lives on the record (`realizes:` → requirements), not on the
  requirement. This is ADR-0018 convention 1: an edge lives once, on the more
  specific side. Obsidian backlinks and the dashboard give the reverse
  direction.
- The record keeps a verbatim copy of every **check item** it verified. A check
  item is an acceptance criterion, a use-case step, an EARS sentence or a prose
  criterion. That copy is the baseline. When the requirement is later edited,
  comparing its current check items with the copy in its latest record shows
  what changed since implementation. This needs no git.
- The state of a requirement (not implemented, planned, implemented, drifted,
  to remove, removed) is a **projection** (ADR-0018). The dashboard and Inspect
  compute it from the records. It is never written into a field, so `status`
  stays maturity.
- It mirrors what exists. A Source (`SRC-NNN`) records where a requirement came
  from (upstream provenance). An implementation record records where it went
  (downstream provenance). The record has its own lifecycle in `status`, the
  same way an Issue does.

**How others do it (brief look).** The tools agree on the core: one artifact per
change that carries the plan and the outcome.
- Spec Kit writes spec, plan and tasks per feature folder.
- OpenSpec writes a change folder with a proposal, tasks and spec deltas, and
  archives it after implementation.
- BMAD writes story files that carry a status and a dev record.
- GSD keeps per-phase plan and summary files, plus a table that maps each
  requirement to its phase.

In all of these, the spec is written inside the change. Here the spec is
already owned by capture and clarify. So Implement must not edit requirements,
and must not keep a hand-maintained status table (ADR-0018 forbids stored
views).

**Rejected alternative A: fields on the requirement.** For example
`implemented: <date>` and `implemented-in: [paths]`, or an `implemented` value
in `status`.
- It is visible in Obsidian at once.
- But every run edits requirement pages.
- The edge sits on the wrong side, and both directions need maintenance.
- There is no place for the plan or the check results.
- A second implementation overwrites the first, so history is lost.
- Scenario 1 cannot be told apart: was the new criterion implemented or not?
  Only git could answer that.
- Using `status` would overload maturity.

**Rejected alternative B: git as the trace.** Commit trailers
(`Implements: FR-011`), PR labels, `git log --grep`.
- It needs no schema change.
- But the dashboard does not mount `.git`, and Obsidian cannot see it.
- Scenario 5 fails completely.
- The trace depends on squash-merge discipline.
- Trailers stay a possible extra, not the source of truth.

**Rejected alternative C: OpenSpec-style change folders.** Proposal, tasks and
requirement deltas, merged into the spec on archive. This duplicates capture,
which already owns requirement edits. It also costs three files per change
where one is enough.

## The loop

**1. Pick.** The human names the items: stories, use cases, EARS or prose
requirements, as wikilinks or IDs. They can also ask "what has drifted?" or
"what is not implemented under FR-010?", and the agent lists candidates from
the projection. Epics and features are not implemented directly. They roll up
from their children.

**2. Readiness check.** For each item the agent confirms three things:
- it has check items;
- no open Issue affects it;
- it is testable ([[INVEST]] "T").

If any item fails, the agent stops and sends it to clarify or capture. It never
implements around an open question. A deprecated item is not a failure: it
means a removal run (scenario 3).

**3. Plan.** The agent reads:
- the items, their parents, and the linked QR and CON pages;
- the earlier records for the items, whose `deliverables:` show where previous
  work went;
- once arc42 exists, the building blocks linked to the items (FR-005).

It then writes `IMP-NNN` with `status: planned`. The plan section says:
- for each check item, what changes in which file;
- the full list of files to touch;
- how each check item will be checked (walk-through, script run, test,
  dashboard view);
- what is explicitly out of scope.

**4. Approve.** The human reads the plan in chat or in Obsidian, edits it or
says go. The agent sets `status: approved` and commits the record alone to
`main` (`implement | plan IMP-NNN <title>`). This makes the planned work visible
on `main` and the dashboard, and reserves the ID (see ISS-017).

**5. Implement.** The agent works on a branch `implement/IMP-NNN-<slug>` and
stays inside the plan. If the plan has to change in substance (other files,
other behaviour, a check item it cannot meet), it stops and goes back to
step 4 with an amended plan.

**6. Check.** The agent walks every check item of every realized requirement,
the old ones as well as the new ones. It fills the check table: the item
verbatim, the result (`pass`, `fail`, `removed`) and the evidence. The record
reaches `done` only when every row passes, or when the human explicitly
accepts a failing row (`fail, accepted by <human>`).

**7. Link back.**
- `deliverables:` gets the files actually changed, as repo paths.
- `status` becomes `done`.
- The delivery section gets the PR link.
- The agent appends `## [YYYY-MM-DD] implement | IMP-NNN <title>` to
  `_system/log.md` and adds an index line.
- It does not touch requirement pages.

**8. Deliver.** The agent opens one PR with the deliverables, the record at
`done`, the log and the index. The PR description repeats the items and the
check table. The human merges; Implement never merges its own PR. If the PR is
closed unmerged, the record becomes `dropped` (commit to `main`).

**Commit policy rows to add (CLAUDE.md, by PR):**

| Change | Delivery |
|---|---|
| Implementation record at `planned`/`approved` | Commit to `main` |
| Deliverables plus record at `done` | **PR** |
| Verify-only record (no deliverables) | Commit to `main` |
| Record set to `dropped` | Commit to `main` |

**Template `_templates/implementation.md`:**

```yaml
id: IMP-NNN
type: implementation
title: <what this run did, verb + object>
status: planned        # planned | approved | done | dropped  (own lifecycle, like Issues)
created: {{date}}
updated: {{date}}
sources: []
related: []            # building blocks, decision records, ISS pages
tags: [implementation]
realizes: []           # [[FR-...]] / [[UC-...]] items planned, built, verified or removed
deliverables: []       # repo paths of files changed; [] = verify-only run
```

The body has four sections: **Plan** · **Check** (a table with one row per
check item: requirement · item verbatim · result · evidence) · **Delivery**
(PR link, or the no-git acceptance line) · **Notes**.

## Traceability model

**Edges.**
- Vertical, already there: source → requirement (`sources:`), requirement →
  parent (`parent:`), requirement → goal (`goal:`).
- Horizontal, new: record → requirement (`realizes:`), record → files
  (`deliverables:`), record → PR (body).
- Later: record → building block or decision record (`related:`).

**Baseline.** The check table of the most recent `done` record for a
requirement. Every record copies **all** current check items of each
requirement it realizes, not only the new ones. So the latest record alone is
always the full baseline.

**Implementation state of a requirement (computed, never stored):**

| State | Rule |
|---|---|
| no record | no record realizes it (honest wording: not "not implemented", see Bootstrap) |
| planned | its latest record is `planned` or `approved` |
| implemented | its latest `done` record's check table equals its current check items, all pass |
| drifted | current check items differ from that table (added, changed or gone items, counted) |
| to remove | the requirement is `deprecated`, but its latest `done` record is not a removal |
| removed | the requirement is `deprecated`, and its latest `done` record marks every row `removed` |

Features and epics show a roll-up of their children, e.g. "4/6 implemented,
1 drifted".

**Questions it answers:**
- *What was changed because of FR-011?* The union of `deliverables` over the
  records that realize it.
- *Why was this file changed?* The records that list the path.
- *What is planned?* The records at `approved`.
- *What has drifted?* The state above.
- *Spec-first ratio (GOAL-004)?* Product PRs with a record against all
  product PRs.

**Obsidian (no Dataview).**
- A requirement page shows its records in the core backlinks pane.
- A record shows its requirements as links and its files as path text.
- Core search finds work in flight:
  `path:wiki/implementations [status:approved]`.
- A graph colour group on `path:wiki/implementations` makes records stand out.
- Drift is **not** visible in Obsidian; it needs a comparison that only the
  dashboard or Inspect runs.

**Dashboard.** It mounts `wiki/`, so the records are there; it needs no `.git`.
Stage 0 adds:
- an *Implementation* panel on each requirement page: the state badge, the
  list of records, and the deliverable paths;
- a state badge per item in the backlog and story map.

Record pages render like other wiki pages. Deliverable paths are shown as text
only, because the code is not mounted.

**Inspect** gets two advisory checks:
- *drift*: list the drifted and to-remove requirements;
- *stale path*: a `deliverables` path of a `done` record no longer exists.
  This is reported, not fixed: records are history.

## The five scenarios

The examples use FR-011, which is really implemented (back-filled as IMP-002,
see Bootstrap). The others are made up for the example: UC-001, FR-013 as
implemented, and BB-001.

### 1. A step or acceptance criterion is added to an implemented requirement

- **Before.** FR-011 has AC1 (hide a section) and AC2 (stays hidden after
  restart). IMP-002 is `done` with two `pass` rows.
- **Change.** A capture adds AC3: "Given a hidden section, when the
  facilitator shows it again, then it reappears for every viewer."
- **Detection.** The dashboard badge for FR-011 turns to *drifted (1 new)*,
  and Inspect lists it. Capture can also warn when it edits a requirement that
  has a `done` record. That is one line in `capture.md`, and optional.
- **Run.**
  - The human says "implement FR-011". The readiness check passes.
  - IMP-007 plans AC3 only, but its check plan re-runs AC1 and AC2. It is
    approved and committed to `main`, so the badge shows *planned*.
  - The branch changes the Configure dialog and `app.py`.
  - The check table has AC1–AC3, all `pass`. The PR is merged.
- **After.**
  - The badge shows *implemented*.
  - IMP-002 is untouched: it is still the true record of AC1 and AC2.
  - "Changed because of FR-011" = IMP-002 ∪ IMP-007 deliverables.
- **Variants.**
  - A *changed* criterion shows as one item gone plus one item new. The plan
    says it is a change.
  - A *removed* criterion shows as "1 gone". The human decides between
    removing the behaviour (a normal run) and keeping it (a verify-only run
    that re-baselines).

### 2. An implemented use case is split in two for readability, behaviour unchanged

- **Before.** UC-001 *Capture a source* has 9 main-flow steps, extensions and
  guarantees. IMP-004 realized it and changed `.claude/skills/capture/SKILL.md`.
- **Change.** Clarify splits it into UC-001 (steps 1–5) and UC-012 (steps
  6–9). The behaviour is unchanged.
- **Detection.** UC-001 is *drifted (4 gone)*. UC-012 has *no record*.
- **Run (verify-only).**
  - The human says "implement UC-001, UC-012".
  - The plan says: "expected: no change; verify each step against the current
    skill". Approval is quick.
  - There is no branch. The agent walks every step and extension of both use
    cases against the existing skill.
  - IMP-009 is written with `realizes: [UC-001, UC-012]`, `deliverables: []`,
    and every row `pass`. It is committed to `main`, with no PR, because no
    product file changed.
- **After.**
  - Both use cases are *implemented*.
  - IMP-004 still points at UC-001, which is still true as history.
  - Rule: implemented requirements are never deleted, only deprecated, so old
    links resolve.
- **If verification fails** (the split shows a step the skill does not do),
  the row is `fail`. The run turns into a normal run with a branch and a PR,
  or the human accepts the row.
- **Why not just copy the rows across?** That would claim a verification
  nobody did. The verify run is cheap and is the honest answer to "no change
  in behaviour".

### 3. An implemented requirement is no longer needed

- **Before.** FR-013 *Hide cross-references and metadata* was implemented by
  IMP-005. It changed the dashboard `app.py`, `templates/page.html` and
  `static/app.js`.
- **Change.** The team decides it is not needed. Capture or clarify records
  why. FR-013 has to become `deprecated`, and only the human demotes, by PR.
- **Detection.** Once deprecated, FR-013 is *to remove*.
- **Run (removal).**
  - The plan starts from IMP-005's deliverables. This is where the trace pays
    off: the agent knows where to look.
  - It also checks which other records list the same files. FR-011 shares
    `app.py`.
  - The plan lists what must stay. It adds FR-011 to `realizes:` as a
    regression item, with its full rows.
  - Approve, then branch.
  - The demotion of FR-013 and the removal go in **one PR**, so the human
    decides both with a single merge.
  - The check table has FR-013's criteria marked `removed` (verified absent)
    and FR-011's criteria marked `pass`.
- **After.**
  - FR-013 is *removed*.
  - Its page stays, deprecated: IDs are never reused, and the IMP-005 and
    IMP-0xx links resolve.
- **Variants.**
  - Dropped before it was ever implemented: no record, nothing to do.
  - Dropped while a record is `approved`: that record becomes `dropped`.

### 4. Once arc42 exists: a component is refactored, or split into two

**Assumption.** FR-006 and FR-007 are done. Building block pages exist, e.g.
BB-001 *Dashboard*. FR-005 links requirements to building blocks, with the edge
on the requirement.

**(a) Refactor, no behaviour change.** Split the 3,000-line `app.py` into
modules.
- **Items.** The requirements BB-001 serves, found from its backlinks.
- **Run.**
  - The plan names the new module structure, behaviour unchanged.
  - The check is a regression over all those requirements' check items, plus
    the dashboard tests.
  - IMP-020 realizes all of them, lists the old and new files, and has
    `related: [[BB-001]]`.
- **After.**
  - Older records still list `app.py`. They are history, and not edited.
  - Inspect's stale-path check notes that some paths moved. That is expected
    after a refactor.
  - "Where does FR-011 live now?" is answered by FR-011 → BB-001 (current)
    plus the latest record's deliverables.
- **Honest cost.** A full regression over ~15 requirements is a long agent
  walk-through. Stage 0 does it; it does not sample.

**(b) Split BB-001 into BB-001 *Dashboard UI* and BB-009 *Projection engine*.**
This is an architecture decision (a decision record, FR-009) and an edit to the
building block view.
- **Plan.**
  - Create the new BB page.
  - Re-point the FR-005 links of the requirements now served by BB-009.
  - Move the code.
  - Regression-check the affected requirements.
- **Re-pointing is drift-neutral.** It edits a trace field on the requirement,
  not its check items, so it does not cause drift.
- **The record.** IMP-021 has `related: [[BB-001]], [[BB-009]], [[<decision>]]`.
  The BB pages and the re-pointed requirement pages are listed in
  `deliverables`, next to the code.
- **Later.** FR-008's planning skill reads the BB view in step 3 to place new
  code. Stage 0 only reads BB pages when they exist.

**Before arc42 the same runs work.** The only difference: "where is it now"
rests on the latest records' path lists, and Inspect flags the stale ones.
This is weaker (see Self-assessment).

### 5. The vault is not under git

**What still works, unchanged:**
- the records, the check tables and the drift projection;
- Obsidian;
- the dashboard, which never needed git.

None of the trace depends on git.

**What changes:**
- There is no branch, no PR, no revert, and no diff to review.
- Delivery after plan approval:
  - Before editing, the agent copies each file it will touch to a temp folder
    outside the vault.
  - It implements in place, then shows the human a diff in chat, made from
    those copies.
  - The human accepts or rejects. On reject, the agent restores from the
    copies.
  - The delivery section records `no git — accepted in chat by <human>,
    <date>`, and the copies are deleted.
- `_system/log.md` is the review trail, as it already is for capture.
- The commit-policy rows do not apply. Approval in chat takes the place of the
  PR merge.
- ID collisions (ISS-017) do not arise, because there is a single writer.

**Recommendation.** The skill offers `git init` once. It does not insist.

## Not in stage 0

- Task breakdown files (Spec Kit `tasks.md`). The plan section is the task list.
- Executable acceptance criteria and test generation. The check is an agent
  walk-through with evidence; tests count as evidence where they exist.
- Requirement IDs as annotations in code (`# realizes FR-011`).
- Commit trailers and PR labels.
- A dedicated dashboard section in the catalog (ADR-0033), a traceability
  matrix route, an Obsidian Bases view.
- EARS and prose check-item parsing in the dashboard. Stage 0 parses story
  acceptance criteria and use-case flows; EARS and prose follow when their
  templates exist (FR-023 to FR-026).
- Parallel implement runs on overlapping files.
- Automatic re-implementation of drifted requirements.
- The planning skill (FR-008) and building-block-aware placement.
- Recording which model or harness implemented a run (useful for QR-001,
  QR-002 and ISS-007).

## Bootstrap

1. **Capture this source** (grill-gated as usual). It becomes:
   - a feature *Implement requirements* with stories for pick + plan +
     approve, check, link back, the state projection, and no-git delivery;
   - glossary terms *implement*, *implementation record* and *check item*;
   - Issues for whatever the closing grill leaves open.
2. **Build stage 0 by hand, in one PR.**
   - ADR-0034: implementation record type, the `realizes`/`deliverables`
     fields, the `status` vocabulary, edge direction, the commit-policy rows.
   - `_templates/implementation.md` and `wiki/implementations/`.
   - `_system/workflows/implement.md` and `.claude/skills/implement/SKILL.md`.
   - `CLAUDE.md`: the type table goes from thirteen to fourteen; add the
     commit-policy rows and a line on the loop.
   - `inspect.md`: the drift and stale-path checks.
   - The ADR-0031 allow-list already covers `_templates/`, workflows and
     skills. `new-project.sh` creates `wiki/implementations/` from the folder
     list.
3. **Back-fill the trace of the hand build.**
   - IMP-001 realizes the stories from step 1. Its check table is filled by
     walking them against what was built.
   - IMP-002 realizes FR-011. Its deliverables come from ADR-0033
     (`_system/dashboard.yaml`, the dashboard Configure code). Then remove
     FR-011's ad-hoc `implemented` tag and callout. That is a draft edit,
     committed to `main`.
4. **First real run: the dashboard part of stage 0 itself.** Run implement on
   the projection stories: the panel, the badges and the check-item parsing.
   The loop builds its own visibility.
5. **Then FR-007 and FR-006** (the arc42 schema), then FR-005, then FR-008.
6. **Other existing capabilities** (the capture skill, inspect, most of the
   dashboard) are back-filled only when someone touches them. Until then they
   show *no record*, which is why the state is worded that way and not
   "not implemented".

## Open questions

1. **`status` for the record's lifecycle** (planned/approved/done/dropped), as
   Issues do, or a separate `state:` field? The first saves a field. But
   anything that filters `main` on `status` for maturity must skip records, as
   it already must skip Issues.
2. **The plan commit to `main` at approval.** Is it worth an extra commit per
   run (visibility, ID reservation)? Or should the record live only in the PR?
3. **Trigger for removal.** `deprecated` needs a PR, and the team ignores
   `status` for now. Should `priority: Won't` also count as "to remove"?
4. **How check items are matched.** Verbatim, normalised (whitespace, link
   aliases), or by LLM judgement? Verbatim makes every typo fix a drift, and
   the cure is a verify-only run.
5. **Where records live.** `wiki/implementations/` (dashboard and Obsidian
   see them), or next to sources in `raw/` (downstream provenance, but `raw/`
   is human-owned)?
6. **Deliverable paths are plain text, not wikilinks.** That bends "every
   cross-reference is a real link". Accept it for non-vault files, or wikilink
   the paths that are vault pages (templates, workflows)?
7. **Back-fill scope** for what is already built: on demand (proposed), or one
   back-fill pass?
8. **IDs.** If requirements lose their IDs (ISS-017, team idea), `realizes:`
   still works on filenames. Do records keep `IMP-NNN`?
9. **Partial implementation.** May a record realize only some check items of
   a requirement on purpose (an increment)? Stage 0 says no: every row is
   checked and failing rows need explicit acceptance.

## Self-assessment

| Criterion | Assessment |
|---|---|
| New content types | **1**: implementation record (`IMP-NNN`, `wiki/implementations/`), a meta type like Issue and Source. |
| New template fields | **2**, on the new type only: `realizes`, `deliverables`. `status` reused with its own vocabulary (Issue precedent). **0** fields added to existing templates. |
| New ADRs | **1** (ADR-0034). Plus `CLAUDE.md` edits (type table, commit policy) in the same PR. |
| Other new files | 1 template, 1 workflow, 1 skill. Two Inspect checks. A dashboard panel and badges, built by the loop itself. |
| Scenario 1: criterion added | Detected as drift by comparing against the latest check table. A normal run covers the new item and regression-checks the old ones. The old record stays as history. |
| Scenario 2: use case split | Drift + *no record*, resolved by a verify-only run (no deliverables, no PR). It proves "no behaviour change" instead of asserting it. |
| Scenario 3: no longer needed | Deprecate, then a removal run guided by the old deliverables, with a regression on requirements that share files. One PR covers demotion and removal. |
| Scenario 4: refactor / split | A regression run over the requirements the block serves. Re-pointing FR-005 links is drift-neutral. Old records stay history. "Where now" comes from requirement → building block. Before arc42 it is weaker (paths only). |
| Scenario 5: no git | Works. The trace never depended on git. Delivery uses before-copies plus a chat diff and chat acceptance instead of a PR. No revert beyond the copies. |
| Works without git? | **Yes**, fully for the trace and visibility. Delivery is weaker (no PR review, no history of the deliverables themselves). |
| Effort to build stage 0 | About 1 day by hand (ADR, template, workflow, skill, CLAUDE.md, Inspect checks). About 0.5–1 day for the dashboard panel and badges as the first run. About 1 hour for back-fill. **2–3 days in total.** |
| Fit with the wiki's conventions | Good. ADR-0018: edge on the instance side, state as a projection, no stored table. Mirrors Source (provenance) and Issue (own lifecycle). Requirement pages untouched, `status` not overloaded for requirements, ADR-0031 allow-list unchanged. Bends one rule: deliverable paths are not wikilinks. |
| **Biggest weakness** | The implemented/drifted state exists only as a computation. It is based on matching check items **verbatim**, so any rewording of a criterion shows as drift (false positives, each cured by a verify run). And it is visible only on the dashboard and in Inspect. In Obsidian a requirement page shows just backlinks to records, not whether it is implemented or out of date. Before arc42, "where is it implemented now" also rests on path lists that go stale after refactors. |
