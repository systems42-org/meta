# Implement — the fourth loop (merged draft)

*Merged from the five drafts in `drafts/` and the judge's scorecard
(`drafts/scorecard.md`): the record of draft B, the scope and re-baseline of
draft A, the normalised compare of drafts D/E, the evidence kinds of draft C,
plus a generated delivery field and a harness-first way of working. Played
through all 24 scenarios in `drafts/stress-scenarios.md`. Revised on
2026-10-17 after an external review for AI fitness: the script now writes the
check-table rows, the judgement steps have decision rules, and test evidence,
trailers and the merge gate are enforced mechanically in stage 0.*

---

## Why

- **Drink our own champagne.** Systems42 is built with itself (ADR-0028). Our
  loops — capture, inspect, clarify — all end in the spec. Nothing turns a
  requirement into a deliverable (a Claude skill, a workflow, a template, a
  script, dashboard code), and nothing records afterwards what was built for
  which requirement, or whether it still matches the spec.
- The need already shows: FR-011 carries an ad-hoc `implemented` tag and an
  "Implemented" note, and FR-010 says "FR-011 (implemented)". Nothing keeps
  either true.
- GOAL-004 (spec and code in sync) has a metric, the spec-first ratio, that
  nobody can measure today. GOAL-007 (lead time from an agreed requirement to
  a shipped feature) has no start and end points to measure.
- Next we need the arc42 schema (FR-006, FR-007) and later a plan skill
  (FR-008). We want to build them *with* Systems42, so the implement loop
  comes first, in its simplest form.

## Where people work

People mostly work **in a harness** (e.g. Claude Code): they ask the agent,
and the agent reads and writes the wiki. Obsidian is where they read and
browse; the dashboard is a helper today, for workshops and stakeholders, and
may grow into the main place for analysts and requirements engineers.

Consequences for the design:

- **The first reader of the delivery state is the agent.** It computes the
  state on demand, with a script, right before it answers. That answer is
  always fresh.
- **Humans who read** (Obsidian, dashboard) see a generated `delivery` field on
  each requirement page. It is refreshed on every merge to `main`.
- **Warnings come where the work happens.** Capture and clarify say so when
  they edit an implemented requirement (stage 0). Harness hooks add a
  session-start summary and warnings on edits (stage 1).
- **The logic lives in one script.** Hooks and other harnesses are thin
  adapters around it, so Systems42 stays harness-neutral (QR-001, QR-002,
  ISS-007).

## The loop

Implement is triggered by a human who wants one or more items realised.

1. **Pick.** The human names the items: stories, use cases, EARS or prose
   requirements, quality requirements, constraints, or decisions. Or they ask
   "what is outdated?" / "what has no record under FR-010?" and the agent
   lists candidates from the delivery state. Epics and features are not
   implemented directly; they roll up from their children.
2. **Ready?** An item is ready when all of these hold — a rule, not a
   judgement:
   - it has at least one element (see Snapshot);
   - no open Issue lists it in `affects`;
   - every element can be given an evidence kind at plan time. An element
     without one is either a question for clarify or a `deferred` row the
     human accepts.

   If an item is not ready, the agent says which rule failed and sends it to
   clarify or capture. It never implements around an open question. A
   deprecated item means a removal run (scenario 3).
3. **Plan.** The agent reads the items, their parents, related QR/CON pages,
   decisions, and the earlier changes for the items (their `deliverables`
   show where previous work went). Once arc42 exists, it also reads the
   building blocks linked to the items (FR-005). It writes a new **change**
   with `status: proposed`, and runs `delivery.py rows <items>`, which writes
   the skeleton of the check table: one row per element, word for word, with
   its fingerprint. The plan **starts with a short summary** — which
   elements, which files, which evidence kinds, in a few lines — and then
   says:
   - for each element, what changes in which file, and how it will be
     checked (and with which kind of evidence);
   - the full list of files to create, change or remove;
   - which decisions the change needs;
   - what is out of scope. **In scope** means exactly the listed elements and
     files; everything else is out of scope.

   Changes stay small: by default one story or one use case per change, so
   that a plan can really be read.
4. **Approve.** The human reads the summary (and the details as needed),
   edits the plan or says go. The agent sets `status: approved` and commits
   the change alone to `main`, so planned work is visible to everyone.
5. **Build.** On a branch `implement/<change-slug>`. The agent stays inside
   the plan. A **change in substance** — a rule, not a judgement — is any of:
   a file added to or removed from the plan's list, an element added or
   removed, an evidence kind changed. Then the agent goes back to step 4.
   Anything smaller it may do, but it writes an **amendment note** in the
   change's Notes saying what and why. Every commit carries the trailer
   `Change: <change-id>`; a git `commit-msg` hook rejects commits on
   `implement/*` branches without it.
6. **Check.** The agent re-runs `delivery.py rows`: if an element changed
   since the plan (scenario 9), the script says so and the agent goes back to
   step 4. The agent walks **every** row — old elements and new — and fills in
   only the result and the evidence. It never writes element text. Then
   `delivery.py validate <change>` rejects the change if a row's text or
   fingerprint was altered, a row is missing, or an evidence kind is unknown.
7. **Verify.** When any row's evidence is `review` or `dry run`, a **fresh
   session** that did not build the change — ideally another model — re-checks
   those rows against the deliverables and adds `verified by <model>,
   <harness>` to each, or turns it to `fail`. The builder does not grade its
   own homework where no test can.
8. **Record.** `deliverables` gets the files actually changed, `status`
   becomes `implemented`, the delivery section gets the PR link, the model and
   the harness. A log entry `## [YYYY-MM-DD] implement | <change-id> <title>`.
   The requirement pages are not edited.
9. **Deliver.** One PR with the deliverables and the change at
   `implemented`. The human merges; branch protection on `main` requires a
   human review, so the agent **cannot** merge its own PR. On merge, a GitHub
   Action runs the `test` evidence of the change's rows and refreshes the
   `delivery` fields on `main`. If the PR is closed unmerged, the change
   becomes `abandoned`.

**Every step can be resumed.** The change's status, its branch and its check
table tell any new session where a run stands: `proposed` → step 4;
`approved` without a branch → step 5; `approved` with a branch and no PR →
step 5 or 6 (rows still empty?); a PR open → step 9. A run that dies costs a
restart, not the work.

## Deliverables are generic

Skills, workflows, templates, scripts and dashboard code all go through the
same loop. There is no separate implement skill per kind of deliverable. When
the deliverable is a Claude skill, implement may use skill-creator to write
and evaluate it.

## Traceability model

### The change

A **change** is a new content type in `wiki/changes/`: one record per run of
the loop. Before the work it holds the plan; afterwards the results. It is the
lasting record of what was done and why — history, like a commit.

```yaml
id: CHG-...            # ID scheme open, see Open questions
type: change
title: <what this change does, verb + object>
status: proposed       # proposed | approved | implemented | abandoned
kind: build            # build | verify | remove | retro | code-first
implements: []         # [[FR-...]] [[UC-...]] [[QR-...]] [[CON-...]] [[decision]]
deliverables: []       # repo paths, or typed entries (setting:, tag:, release:)
created: / updated: / sources: / related: / tags:   # universal fields
```

Body: **Plan** · **Check** (one row per element) · **Delivery** (PR link,
model, harness — or the no-git acceptance line) · **Notes**.

Kinds:

| Kind | When | Deliverables |
|---|---|---|
| build | something is built or changed | files |
| verify | the spec moved, the behaviour should not have: split, merge, rewording, notation change; also a re-check after a schema migration | none |
| remove | a deprecated requirement's implementation is removed | files removed |
| retro | back-filling something built before the loop existed | files (as found) |
| code-first | a deliberate hotfix came first, the spec followed (scenario 19) | files (from the hotfix) |

### The snapshot: elements and fingerprints

A change records *which version* of each requirement it realised, as rows in
its check table. The rows are the **elements** of the requirement:

| Notation | Elements |
|---|---|
| User story / prose requirement | acceptance criteria |
| Use case | main-flow steps and extensions |
| EARS requirement | the EARS sentence |
| Quality requirement | the scenario (stimulus, response, response measure) |
| Constraint, decision | the constraint or decision statement |

Each row stores the element **word for word** (readable, works without git)
and a **normalised fingerprint**. Both are written by the script
(`delivery.py rows`), never by the LLM — agents skim and paraphrase, so the
one step that must be exact is mechanical. The fingerprint rule:
formatting removed, links replaced by their display text, whitespace
collapsed, requirement IDs masked. The rule is versioned (`fp1`). A typo fix,
a renamed link or a renumbered ID does not change the fingerprint; a change
in wording does.

Row results: `pass` · `fail, accepted by <human>` · `deferred, accepted by
<human>` · `removed` (verified absent) · `moved → [[X]]` · `one-off` (true
once, not re-checked).

Evidence kinds: `test <path::name>` · `command <cmd>` · `dry run` ·
`review` · `judged by <human>, <date>`. A reviewer can see at a glance how
strong each "pass" is. `review` and `dry run` rows carry `verified by <model>,
<harness>` from the verify step (step 7).

Only `test` evidence is executed automatically, by the Action through a fixed
test runner. `command` evidence is never executed by CI: it would run commands
an agent wrote into a wiki page.

### Links

| Link | Stored in |
|---|---|
| Item ← change | the change's `implements`. Backlinks show it from the item's side. |
| Change ← deliverables | the change's `deliverables`; with git also `Change:` trailers on commits. |
| Which version was built | the check table: word-for-word text plus fingerprint per element. |
| Where it lives *now* | arc42, once it exists: requirement → building block (FR-005). Deliverables lists are history and are never rewritten. |

### Delivery state

The state of a requirement is computed from its latest changes and its
current elements:

| State | Rule |
|---|---|
| no record | no change implements it (honest: not "not implemented" — much was built before the loop) |
| planned | its latest change is `proposed` or `approved` |
| implemented | its latest `implemented` change's fingerprints match its current elements, all rows pass |
| partial | as implemented, but some rows are `deferred` |
| outdated | at least one element is new, changed or removed since that change (with counts) |
| failing | a `test` evidence of its latest change failed on the Action's last run |
| to remove | the requirement is deprecated, and its implementation is not yet removed |
| removed | deprecated, and a `remove` change (or a `verify` change with all rows `moved` or "kept on purpose") closed it |

Plus a flag, not a state: **touched outside the loop** — with git, a
deliverable of the latest change was modified by a commit without a `Change:`
trailer since that change was merged (scenario 6).

Features and epics show a roll-up of their children ("4/6 implemented, 1
outdated").

### The script

`_system/scripts/delivery.py`, one script for agent, Action and humans:

- `status [item]` — the state of one item or of all, with the delta.
- `diff <item>` — current elements vs. the latest check table: new, changed,
  removed, moved.
- `files <item>` — what was changed because of it (union of `deliverables`).
- `why <path>` — which changes list this file ("no change" is an honest
  answer).
- `rows <item...>` — writes the check-table skeleton for a change: one row
  per element, word for word, with its fingerprint. Re-run in step 6 to
  detect elements that changed since the plan.
- `validate <change>` — rejects a change whose rows were altered, are
  missing, or name an unknown evidence kind.
- `test <change>` — runs the `test` evidence of a change's rows (used by the
  Action).
- `refresh` — writes the `delivery` field into every requirement page.

### The generated delivery field

```yaml
delivery: outdated   # generated by delivery.py — do not edit
```

- Written **only on `main`**, by a GitHub Action after every merge. The same
  Action first runs the `test` evidence of the merged change's rows, then
  refreshes (one bot commit `trace | refresh delivery state` if anything
  changed). Branches never
  write it, so parallel branches cannot conflict over it.
- Without git or CI, `delivery.py refresh` is run by inspect or by
  `dashboard.sh` on the host.
- The fingerprint ignores frontmatter, so writing the field never makes a
  requirement outdated.
- **ADR-0018 is amended**: derived values may be written into pages when a
  script regenerates them mechanically. This fits the Karpathy pattern — the
  wiki is a compiled artifact the machine keeps current; ADR-0018's ban was
  against hand-maintained views that drift.

### Visibility

- **In the harness:** the agent runs `delivery.py`; the report workflow gets a
  delivery report. Stage 0: capture and clarify run `status` before editing a
  requirement and say so if it is implemented. Stage 1: hooks (see below).
- **In Obsidian:** the `delivery` field in the Properties panel, searchable
  with `[delivery:outdated]`; changes are pages with backlinks on the
  requirement.
- **On the dashboard:** reads the field and the changes from `wiki/` (no new
  mount): a badge per item in backlog and story map, a delivery panel per
  requirement (state, delta, changes, files), a filter "outdated". The
  dashboard's type maps (`app.py`, tests) need the new type.

### Commit policy rows (CLAUDE.md, by PR)

| Change | Delivery |
|---|---|
| Change at `proposed` / `approved` | Commit to `main` |
| `build` / `remove` / `retro` / `code-first` change at `implemented`, with deliverables | **PR** |
| `verify` change (no product file changed) | Commit to `main` |
| Change set to `abandoned` | Commit to `main` |
| Delivery field refresh | Bot commit to `main` by the Action |
| Deprecating a requirement + removing its implementation | **One PR** — the human decides both with one merge |

### Mechanical guardrails

The weakest points of a loop run by agents are the steps that rely on the
agent's discipline. Stage 0 turns them into mechanisms:

| Guardrail | Replaces | How |
|---|---|---|
| Rows written by the script | the agent quoting elements word for word | `delivery.py rows` + `validate` |
| Decision rules | judgement on "ready", "in scope", "change in substance" | the rules in steps 2, 3 and 5 |
| Test evidence on merge | a "pass" that is only a claim | the Action runs `test` rows; failures → `failing` |
| Independent verifier | the builder grading its own `review` rows | step 7, a fresh session, ideally another model |
| Trailer hook | remembering `Change:` | a `commit-msg` git hook on `implement/*` branches — harness-neutral |
| Merge gate | "the agent never merges its own PR" as a rule | branch protection on `main`: a human review is required |
| Small changes + summary | a long plan approved without being read | one story or use case per change; the plan opens with a summary |

Harness hooks (stage 1) come on top: they warn earlier, but every guardrail
above works without them.

## The 24 scenarios

### 1. A step or acceptance criterion is added to an implemented requirement

FR-011 has AC1 and AC2; CHG-a is `implemented`. Clarify adds AC3 ("an
un-hidden section reappears for every viewer"). Clarify runs `status`, sees
FR-011 is implemented, and says: "this makes FR-011 outdated (1 new)". After
the merge to `main`, the Action sets `delivery: outdated`. "Implement FR-011":
the plan covers AC3 only but re-checks AC1 and AC2. CHG-b's check table has
all three rows `pass`. FR-011 is `implemented` again; CHG-a stays as history.
`files FR-011` = CHG-a ∪ CHG-b.

### 2. An implemented use case is split in two, behaviour unchanged

UC-005 (9 steps) was built by CHG-c. Clarify splits it into UC-005 (steps
1–5) and UC-012 (6–9). Clarify knows it split an implemented requirement and
proposes a **verify** change at once: `implements: [UC-005, UC-012]`, no
deliverables. The human approves; the agent walks every step of both use
cases against the existing deliverables and records the rows (`pass`). Commit
to `main`, no PR. Both are `implemented`. UC-012's history starts at the
verify change, which names CHG-c in its notes. If a step fails the walk, the
change turns into a build change with a PR.

### 3. An implemented requirement is no longer needed

FR-013 was built by CHG-d (dashboard `app.py`, `page.html`, `app.js`). The
team drops it. A **remove** change: the plan starts from CHG-d's deliverables
and runs `why` on each file — `app.py` is also in FR-011's changes, so FR-011
joins `implements` as a regression item. One PR carries the deprecation of
FR-013 and the removal. Rows: FR-013's elements `removed`, FR-011's `pass`.
FR-013 is `removed`; its page stays (IDs are never reused). Keeping the code
on purpose is a `verify` change noting "kept on purpose", also ending in
`removed`.

### 4. Refactoring or splitting a component (arc42 exists)

The Dashboard block is split into Dashboard UI and Projection engine. This is
a decision, so the change `implements` that decision; `related` names both
blocks. No requirement changed, so no delivery state changes — correct. The
plan re-links the requirements from the old block to the new ones (FR-005;
FR-008's second criterion once the plan skill exists). The check table
re-walks every element of every requirement linked to the affected blocks: a
regression list at no extra writing cost. Old changes keep their old paths;
"where is it now" comes from arc42.

### 5. The vault is not under git

Changes, check tables, fingerprints, `delivery.py` and the field are all
files; nothing in the trace needs git. Delivery without a PR: before editing,
the agent copies every file it will touch to a temp folder outside the vault,
implements in place, shows a diff in chat, and the human accepts or rejects
(reject = restore from the copies). The delivery section records "no git —
accepted in chat by <human>, <date>". `refresh` is run by inspect or
`dashboard.sh`. Lost: revert, trailers, the "touched outside the loop" flag,
the spec-first ratio.

### 6. Code changes outside the loop

Someone edits the hide-list code by hand; FR-011 is unchanged. Stage 0, with
git: `status` flags FR-011 **touched outside the loop** (a deliverable of
CHG-b changed in a commit without a `Change:` trailer). The flag says
"possibly affected", not "broken". If the hand edit reaches `main` by a merge,
the Action runs the `test` evidence of FR-011's latest change, and a broken
behaviour turns FR-011 to **failing** — for the share of rows that have test
evidence. The human runs a verify change (re-check) or records a code-first
change (19). Stage 1: a hook warns at the moment of the edit. Without git,
stage 0 sees nothing.

### 7. A merged change is reverted

The PR of CHG-b is reverted. The revert also reverts the change's own edit
from `approved` to `implemented`, so CHG-b is `approved` again on `main` and
FR-011 shows **planned**, not falsely implemented. The Action refreshes the
field. The agent (or inspect) notices an `approved` change with no open branch
and asks: abandon or re-run? A code-only revert (some files only) is caught by
the "touched outside the loop" flag.

### 8. Partial delivery

Only AC1 and AC2 of three are built now. The human accepts AC3 as
`deferred` in the plan; the check table records it. FR-011 is **partial
(2/3)**. A later build change covers AC3. A feature delivered over several
PRs is several changes, each implementing some of its stories; the feature
rolls up ("3/5 implemented").

### 9. The requirement is edited while its change is approved but not merged

Step 6 re-runs `delivery.py rows` before checking: if an element's
fingerprint differs from the plan, the script says so and the agent amends the
plan (back to step 4).
If the edit lands on `main` after the PR is opened, the merge brings a check
table that no longer matches → FR-011 is **outdated** right after merge, the
correct state. Nothing is wrong in a stored field, because branches never
write it.

### 10. Two parallel changes touch the same requirement or the same files

Two sessions, two branches. IDs: a counter collides (ISS-017); a date-slug ID
does not (open question). The delivery field cannot conflict (written only on
`main`). The same files: an ordinary git conflict, resolved by the human; the
second change re-runs its check after rebasing. The same requirement: the
change merged last is the latest (`updated`); its check table must cover all
elements, so it is the full baseline.

### 11. Cross-cutting

A quality requirement "the dashboard answers within 1 s" is realised across
many files: one change implements the QR, its element is the scenario, the
evidence a measurement command. One file serving many requirements appears in
several changes' deliverables; `why <path>` lists them. Global constraints
(English only, ADR-0028) are **standing inputs** named once in the workflow,
not in every change, so editing them does not churn changes.

### 12. Two requirements are merged into one

UC-005 and UC-006 are merged into UC-005; UC-006 is deprecated. A verify
change implements both: UC-005's rows `pass`, UC-006's rows `moved →
[[UC-005]]`. UC-005 is implemented; UC-006 is **removed (merged into
UC-005)**. Inspect proposes this verify change when "removed" elements
reappear word for word on another page.

### 13. Re-parenting or re-numbering

Re-parenting (FR-021) changes `parent:`, not the elements: no state changes.
Re-numbering (FR-020): the move script rewrites `implements:` links vault-wide;
the fingerprint masks IDs, so quotes in check tables stay valid.

### 14. Export to a new project

Changes live in `wiki/`, which is never exported (ADR-0031). Deliverables
carry no Systems42 references. The new vault starts with its own
requirements at "no record". The Action (`.github/workflows/delivery.yml`)
and `delivery.py` are product files and go on the allow list; they contain
nothing Systems42-specific.

### 15. Code with no requirement behind it

Stage 0: `why <path>` answers "no change" for such a file — honest, not
hidden. Stage 1: `delivery.py orphans` = the ADR-0031 allow list minus the
deliverables of all current changes. The spec-first ratio (GOAL-004) =
product commits with a `Change:` trailer of kind build/remove/verify, against
all product commits; code-first changes count as negative (git only).

### 16. The AI claims "pass" wrongly

Four layers, all in stage 0:
- **Test rows are observed, not claimed.** The Action runs them on merge; a
  false "pass" backed by a test turns the requirement to failing.
- **Review and dry-run rows get a second pair of eyes.** The verify step
  (step 7) is a fresh session, ideally another model, that did not build the
  change.
- **Judged rows need a human's name** and are kept only if the human merges
  the PR, which shows the whole check table.
- **Every later change re-walks all rows** of the requirement.

What remains: a `review` row verified by a second model is still a judgement,
not an observation — the evidence kind says so.

### 17. Notation change without behaviour change

A story is rewritten as EARS sentences. Every element changes form, so the
requirement is outdated with all elements "removed" and "new". Clarify knows
it changed the notation and proposes a verify change: the new elements are
walked against the deliverables, the old rows recorded as `moved → [[same
page]]`. Costly but honest: the verify proves the behaviour still matches the
new form.

### 18. Trace-schema migration

The fingerprint rule changes from `fp1` to `fp2`, or a template heading
changes. The word-for-word text is in every row, so the script re-fingerprints
mechanically. A **schema migration** is one PR by the agent that rewrites
every row's fingerprint with `fp2` and keeps the text. No re-verification, because nothing changed in
spec or code. During the transition the parser accepts both headings. The
human approves one PR, not hundreds of requirements.

### 19. Deliberate code-first change

A hotfix lands first (commit without a `Change:` trailer, "touched outside the
loop" flag). Capture updates the spec afterwards. A **code-first** change
records the hotfix commit as its deliverables, checks the updated elements,
and is counted as negative in the spec-first ratio. Recorded honestly, not
disguised as a normal run.

### 20. Harvest back

A spawned project improves a workflow with implement. Its changes live in its
own `wiki/` and stay there (project content). `new-project.sh harvest` brings
the workflow file back to Systems42, where it arrives without a change:
`why` answers "no change". If Systems42 captures a requirement for it, a
`retro` change records it.

### 21. One-off criteria

"When this feature ships, existing ADRs have been reviewed" (FR-009): the row
is `one-off`, evidence `judged by <human>, <date>`. It counts as passed and is
not re-walked by later changes. If the criterion's text changes, it is
outdated like any other element.

### 22. Abandoned or crashed run

The change is `approved` on `main`; the branch holds partial work; FR-011
shows **planned**. When the agent next starts the loop (or inspect runs), it
finds an approved change with a branch and no PR and asks: resume, or
abandon (branch deleted, change `abandoned`)? Resuming uses the resume rule
under The loop: rows still empty means step 6 has not run. Without git, the before-copies
are still there and the agent offers to restore them.

### 23. A different model or harness re-runs a check

The delivery section records model and harness, and each verified row says
which model verified it (step 7). A re-check by another model is a verify
change with its own rows. If it disagrees (`fail` where the first
said `pass`), the row needs the human. Test and command evidence is
model-independent; review and dry-run evidence is not, and the evidence kind
makes that visible.

### 24. Non-file deliverables

`deliverables` accepts typed entries: `setting: dashboard.yaml hidden`,
`tag: v0.3.0`, `release: starter-kit 0.3`. The rows use `command` or
`judged` evidence (e.g. `git tag -l v0.3.0`). `why` works on paths only.

## Roadmap

**Stage 0 — built by hand, then used:**
- the change type, template, folder, `kind`/`implements`/`deliverables`;
- `delivery.py` (status, diff, files, why, rows, validate, test, refresh)
  with the `fp1` rule;
- the generated `delivery` field and the GitHub Action that runs `test`
  evidence and refreshes the field on `main`;
- the mechanical guardrails: the `commit-msg` hook, branch protection on
  `main`, the decision rules, the verify step;
- `_system/workflows/implement.md` and `.claude/skills/implement/`;
- capture and clarify warn when they edit an implemented requirement;
- a delivery report in the report workflow;
- dashboard: badge, panel, filter;
- ADRs: the change type and the loop; the ADR-0018 amendment for derived
  fields. `CLAUDE.md`: type table, commit-policy rows.

**Stage 1:**
- harness hooks, first in this list: session-start summary; warning after
  editing an implemented requirement; warning after editing a deliverable
  outside an open change;
- the Action runs the **whole** test suite on every merge, not only the
  merged change's rows, so code changed outside the loop turns failing too
  (`verifies:` markers in test files, from draft C, map tests to elements);
- block-ID anchors on elements (draft C), replacing word-for-word matching for
  splits, merges and rewording;
- `delivery.py orphans` and the spec-first ratio.

**Stage 2:** a Systems42 Obsidian plugin for a live state between merges, if
people reading in Obsidian ask for it.

## Not in stage 0

- A separate plan skill (FR-008) and building-block-aware placement.
- Running the whole test suite on every merge; executing `command` evidence
  in CI (never, for safety).
- Anchors, orphan reports, the spec-first ratio, harness hooks.
- Parallel implement runs on overlapping files.
- Automatic re-implementation of outdated requirements.
- Regenerating deliverables from the spec (draft D) — maybe one experiment
  later, on a small workflow file.

## Bootstrap

1. **Capture this source** (grill-gated). Expected: a feature "Implement
   requirements" with stories (loop, change, snapshot, delivery state,
   script, field + Action, warnings, no-git delivery); glossary terms
   *change*, *element*, *delivery state*, *verify change*; Issues for what the
   closing grill leaves open.
2. **Build stage 0 by hand**, in one PR: ADRs, template, workflow, skill,
   script, Action, `commit-msg` hook, `CLAUDE.md`, capture/clarify warning
   lines. Branch protection on `main` is set by a human in GitHub's settings.
3. **Back-fill:** a `retro` change for the stage-0 build itself; a `retro`
   change for FR-011 (deliverables from ADR-0033). Remove the ad-hoc notes on
   FR-011 and FR-010. Draft C found that FR-011's test checks nav and footer,
   not "route and search hits remain" — the retro row says so (`review`
   evidence, or the test gets the missing assertions).
4. **First real run:** the dashboard part of stage 0 (badge, panel, filter) —
   the loop builds its own visibility.
5. **Then** FR-007 and FR-006 (arc42 schema), FR-005, then the plan skill
   (FR-008).

## Open questions

- **Readiness gate.** Any status with an explicit go from the human (fits the
  "everything stays draft" decision, CON-003), `review` and up, or `accepted`
  only?
- **Change IDs.** A counter (`CHG-NNN`, collides across branches, ISS-017) or
  a date-slug (`CHG-2026-10-16-arc42-schema`, never collides)?
- **Plan commit at approval.** Worth one extra commit per run on `main`
  (visibility), or should the change live only in the PR?
- **Bot commits vs. branch protection.** Branch protection must require a
  human review for PRs and still let the Action push its refresh commit. Is
  one bot commit per merge acceptable noise?
- **When to verify.** A fresh verifier session for every `review` / `dry run`
  row (proposed), or only above a threshold? Must it be another model?
- **Partial deliveries.** Allow `deferred` rows in stage 0, or require a
  story split instead?
- **`kind` values.** Are build / verify / remove / retro / code-first the
  right set?
- **Uncheckable elements.** Can a change be `implemented` when a row's only
  evidence is `review`?
- **Names.** "Change", "element", "delivery state", "verify change" — and is
  implement the fourth loop next to capture, inspect and clarify?

## Self-assessment

| Aspect | Assessment |
|---|---|
| New content types | 1 (change) |
| New fields | 3 on the change (`kind`, `implements`, `deliverables`); 1 generated field on requirement templates (`delivery`) |
| ADRs | 2: change type + loop; ADR-0018 amendment for derived fields |
| Other files | template, workflow, skill, `delivery.py`, one Action, one `commit-msg` hook, dashboard panel/badge |
| 1 step added | outdated with delta; build change re-checks all |
| 2 split | verify change, proposed by clarify at the moment of the split |
| 3 dropped | to remove → remove change, shared files via `why`; one PR with the deprecation |
| 4 refactor/split | change implements the decision; regression re-walk; state unchanged |
| 5 no git | trace works; delivery by before-copies + chat diff |
| 6 code outside loop | flag "touched outside the loop" (git); test rows of the latest change run on merge; the whole suite in stage 1 |
| 7 revert | change falls back to approved → planned; code-only revert flagged |
| 8 partial | `deferred` rows → partial; features roll up |
| 9 edited mid-flight | re-read before check; outdated after merge if missed |
| 10 parallel | field never conflicts; IDs depend on the open question |
| 11 cross-cutting | QR/CON implementable; `why` per file; standing inputs |
| 12 merged | verify change with `moved` rows; source shows removed (merged) |
| 13 re-parent/renumber | no effect / link rewrite; IDs masked in fingerprints |
| 14 export | nothing Systems42-specific in product files |
| 15 orphans | `why` answers honestly; orphan list in stage 1 |
| 16 wrong pass | test rows run on merge; independent verifier for review rows; judged rows named; re-walk |
| 17 notation change | verify change; costly but honest |
| 18 schema migration | mechanical re-fingerprint from the stored text, one PR |
| 19 code-first | code-first change, counted negative |
| 20 harvest | arrives without a change; retro if captured |
| 21 one-off | `one-off` rows, not re-walked |
| 22 crashed run | every step resumable from status + branch + rows |
| 23 other model | model + harness recorded; disagreement goes to the human |
| 24 non-file | typed deliverable entries |
| Works without git | yes for the trace; delivery and some flags are weaker |
| Effort for stage 0 | about 3–4 days with AI help: the script (now with rows, validate and test), the Action and the hook are the new parts compared with draft B |
| Biggest weakness | Most of what Systems42 delivers is prose, so most rows are `review` evidence: a second model's judgement, not an observation. Only the test share of rows is watched in stage 0, and only the merged change's tests run. Word-for-word elements make splits and notation changes cost a verify change until anchors arrive. |
