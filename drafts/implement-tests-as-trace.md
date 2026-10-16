# Implement — tests are the trace

*Draft loop definition, one of several alternative designs for the fourth
loop. To be compared with the others; not yet captured.*

---

## Why

Systems42 has three loops — capture, inspect, clarify — and all three end in
the spec. Nothing turns a requirement into a product deliverable (a skill, a
workflow, a template, a script, dashboard code), and nothing tells us later
whether that deliverable still does what the requirement says.

The need is already visible:

- FR-011 carries an ad-hoc `implemented` tag and a `[!done] Implemented`
  callout, written by hand "so the backlog reflects it". Nothing keeps that
  note true. If the hide list were removed tomorrow, FR-011 would still say
  implemented.
- GOAL-004 (spec and code in sync) has no carrier and no way to measure its
  metric.
- FR-008 asks the AI to use the architecture when it generates code, and a
  later "plan" skill is expected to build on whatever this loop leaves behind.
- `status` is maturity (draft → review → accepted → deprecated), and the team
  decided on 2026-10-12 that everything stays draft for now. So "implemented"
  cannot live in `status`.

The idea of this approach: **a requirement is implemented when every one of its
acceptance criteria has a check, and the check passes.** The link from
requirement to deliverable is not a note on the page; it is the check itself.
A note can say "implemented" while the code is gone. A check that fails says so.

This fits what the wiki already says about acceptance criteria: the anchor
`[[acceptance-criteria]]` calls them "the check that says done and correct".
This approach takes that literally.

## The loop

Implement is triggered by a human who wants one or more requirements built,
changed or removed.

1. **Human picks items.** One or more requirements (stories, use cases, EARS
   sentences), or single criteria ("the two unchecked criteria of FR-007").
   The current delivery state (see below) helps to pick.
2. **AI plans.** For every criterion of the picked items:
   - give it a stable anchor if it has none (see Traceability model);
   - say which **check** will prove it, of which kind (test, eval, rule,
     judged), and where the check will live;
   - say which deliverable files will change;
   - say whether the check is expected to fail first (not built yet) or pass
     first (already built, only not verified).
   Work that serves no criterion (a refactor, a helper) is listed separately
   as "no criterion", with a reason. A criterion the AI cannot turn into a
   check is not quietly skipped: it is put to the human as a question (it is a
   spec defect, and goes to clarify if unanswered).
3. **Human approves the plan.** In chat. Nothing is written before this,
   except reading and running the tracer. The approval covers the list of
   criteria, the kind and location of each check, and the files to change.
   The human may downgrade a check ("judged is fine here") or upgrade one.
4. **AI anchors.** Missing criterion anchors are added to the wiki pages and
   committed to `main` straight away (a draft wiki edit, allowed by the commit
   policy). This "anchor commit" comes first so that two parallel implement
   branches cannot give the same criterion two different anchors.
5. **AI writes the checks first.** On a branch `implement/<slug>`. Each new
   check carries its marker with the flag `(planned)`. The AI runs them: a
   check expected to fail must fail. A check that passes before anything was
   built means the criterion was already met; that is reported, not hidden.
6. **AI implements.** Changes the deliverables until the planned checks pass,
   removes the `(planned)` flags, and runs **all** checks, not only the new
   ones. Other criteria's checks must stay green.
7. **AI links back.** Runs `trace sign` to record the criterion fingerprints in
   the new markers, regenerates the trace, and appends a `_system/log.md`
   entry `## [YYYY-MM-DD] implement | <items>` listing per criterion: check,
   result, files changed. Commit messages carry `Verifies: ^ac-…` trailers.
8. **AI opens a PR.** Product files (`_system/`, `.claude/skills/`,
   `_templates/`) go by PR anyway under the commit policy. The PR description
   holds the approved plan, the trace diff (state of each criterion before
   and after), and the list of judged criteria that need the human's
   attestation. Only the human merges.

Status is never touched by the loop. A draft requirement can be implemented;
an accepted one can be unverified. The two are independent axes.

## Traceability model

### Criterion anchors

Every checkable line gets an Obsidian **block ID** at its end:

```markdown
**Acceptance criteria.** > follows [[acceptance-criteria]]
- Given the Configure dialog, when the facilitator hides a section, then it no
  longer appears for any viewer, while its route and search hits remain. ^ac-hidden-section-gone-for-all
- Given the dashboard is restarted, then the hidden sections stay hidden. ^ac-hide-list-survives-restart
```

Checkable lines in stage 0:

- acceptance criteria of a functional requirement (any stereotype, since
  FR-009 is a feature and has criteria);
- main-flow steps and alternate/exception flows of a use case;
- an EARS sentence (once FR-025 exists), which is one line anyway.

Rules for anchors:

- Prefix `^ac-`, then a short descriptive slug. Only letters, digits and
  dashes (Obsidian's rule for block IDs).
- **Unique across the vault**, not only per page. The tracer reports
  duplicates as errors.
- An anchor names the criterion, not its location. It never contains the page
  ID. When the line moves to another page, the anchor moves with it and stays
  valid.
- Anchors are added lazily, by implement (step 4), not by capture. Capture
  and clarify must **preserve** anchors when they rewrite a line. That is one
  added sentence in `capture.md`.

Why block IDs: they are native Obsidian. `[[FR-011-…#^ac-hide-list-survives-restart]]`
is a working link with hover preview, the ID is hidden in Reading view, and no
frontmatter field is needed. They also do not depend on requirement IDs, which
matters because ISS-017 may still drop IDs for requirements.

### Fingerprints

The tracer computes a **fingerprint** for every anchored line: the first 8 hex
digits of a sha256 over the normalised text (anchor removed, whitespace
collapsed, `[[target|alias]]` replaced by its alias, `**` and `*` removed).
Normalising keeps line wrapping and page renames from changing it; a change of
wording does change it.

### Check markers

A check names the criteria it verifies with one marker line, in whatever
comment syntax its file allows:

```
verifies: ^ac-hide-list-survives-restart @3f9a1c2e
verifies: ^ac-unhidden-section-returns @b01d77e4 (planned)
```

- `^ac-…` — the anchor, without page.
- `@xxxxxxxx` — the fingerprint of the criterion text the check was written
  against. Written by `trace sign`.
- `(planned)` — the check is part of an approved plan and not expected to pass
  yet. The runner skips it.

A check may verify several criteria (several markers); a criterion may have
several checks. The tracer finds markers with one regular expression over the
check roots, so the grammar is the same in Python, JSON, YAML or Markdown.

### Check kinds and where they live

| Kind | For | Lives in | How it runs | Result source |
|---|---|---|---|---|
| **test** | dashboard code, scripts | next to the code, e.g. `_system/apps/dashboard/tests/`, `_system/scripts/test-*.py` | tracer runs each marked function in its own subprocess (the existing test files do setup at import, so they cannot share one process) | exit code |
| **rule** | templates, workflows, `CLAUDE.md`, skill files as text | `_system/checks/*.py`, same plain-Python style as `test_template_contract.py` | as test | exit code |
| **eval** | the behaviour of a Claude skill | the skill's `evals/evals.json` (skill-creator format), marker as a `"verifies": […]` key on the eval | not by the tracer; run with skill-creator when the skill changes | latest `grading.json` in the skill's workspace, with date, model and pass rate |
| **judged** | what no machine can check (visual layout, a one-off migration, a human-only process) | one file, `_system/checks/judged.md`, one line per criterion | not run | the line itself: who, when, what was looked at |

A judged line:

```markdown
- verifies: ^ac-hierarchy-drawn-as-diagram @5be2c011 — judged 2026-10-20 by <human>:
  opened /backlog on this vault, epics, features and stories drawn as nodes.
```

The AI may draft a judged line; only the human makes it true, by keeping it in
the PR they merge.

Which folders count as check roots is project content, so it goes into
`_system/wiki.yaml` (one new key, reset by `new-project.sh new`):

```yaml
checks:
  - {path: _system/apps/dashboard/tests, kind: test}
  - {path: _system/scripts, kind: test}
  - {path: _system/checks, kind: rule}
  - {path: .claude/skills, kind: eval}
```

### Delivery state (computed, never stored in a page)

Per criterion:

| State | Meaning |
|---|---|
| untraced | a checkable line without anchor — the tracer cannot tell anything |
| unchecked | anchored, no check names it |
| planned | only `(planned)` checks name it |
| verified | every non-planned check passed in the last run, fingerprints match |
| judged | only a judged line names it, fingerprint matches |
| failing | at least one check failed in the last run |
| stale | a check's fingerprint differs from the criterion's current text |

Per check: **orphan** (its anchor is not found anywhere), **duplicate anchor**.

Per requirement: a count, e.g. "FR-011: 2/3 verified, 1 unchecked". A
requirement is **implemented** when all its anchored criteria are verified or
judged and none is untraced. Epics and features roll up from their children.

Honest naming: the tracer knows *verified*, not *implemented*. A criterion with
no check may well be built (FR-011 was built before any of this). Absence of a
check is absence of evidence, and the reports say "unchecked", never "not
implemented".

### The tracer

One script, `_system/scripts/trace.py`, with three commands:

- `trace scan` — static, fast, no execution: read all wiki pages, find anchors
  and untraced lines, compute fingerprints, scan the check roots for markers,
  report orphans, duplicates, stale markers. Combined with the last run's
  results it writes the two outputs below.
- `trace run [FR-011 | ^ac-…]` — run the test and rule checks (all, or those
  for the given items), read the latest eval gradings and `judged.md`, then
  `scan`.
- `trace sign ^ac-… [--all-stale]` — rewrite the fingerprint in the markers of
  that criterion to its current text. Used after a check was re-confirmed
  against a reworded criterion.

Outputs, both git-ignored:

- `_system/trace.json` — machine-readable, for the dashboard.
- `_system/trace.md` — for Obsidian (see Visibility).

A `make trace` target wraps `trace run`.

### Planned vs. implemented

- **Planned** is visible in the files: a `(planned)` marker on a check. It
  survives a merge to `main` if a PR delivers only part of a plan, so a
  half-done item shows "2 verified, 1 planned" on `main`, not only on the
  branch.
- **Implemented** is the computed state above.
- A plan that was approved but never started leaves no trace except the PR
  description and the log. That is a gap (see Open questions).

### Horizontal traceability: what was changed because of a requirement

Tests answer "what proves this criterion", not "what files were changed for
it". Stage 0 records the second in two places:

- `_system/log.md`, the implement entry: per criterion, the check and the
  files changed. Works with and without git; greppable by anchor.
- Commit trailers `Verifies: ^ac-…` on the implement commits:
  `git log --grep '^ac-hide-list'` then lists the commits and their diffs.

The other direction — "why does this file exist?" — is answered by the
markers of the checks next to it, and by `git log` on the file. Code that no
check exercises has no answer. That is the price of this approach (see
Self-assessment).

### Visibility in Obsidian

No Dataview, so no live queries. Instead:

- The anchors are links. `[[FR-011-configure-what-the-dashboard-shows#^ac-hide-list-survives-restart]]`
  previews the criterion on hover.
- The generated `_system/trace.md` has one section per requirement and one
  line per criterion, each line a block link with state and check:

  ```markdown
  ## [[FR-011-configure-what-the-dashboard-shows|FR-011]] — 2/3 verified, 1 unchecked
  - verified — [[FR-011-configure-what-the-dashboard-shows#^ac-hidden-section-gone-for-all|hidden for all viewers]] — test `dashboard/tests/test_dashboard_config.py::test_hidden_section_and_area_leave_nav_and_footer` — 2026-10-16
  - verified — [[FR-011-configure-what-the-dashboard-shows#^ac-hide-list-survives-restart|survives restart]] — test `…::test_write_is_in_place_and_round_trips` — 2026-10-16
  - unchecked — [[FR-011-configure-what-the-dashboard-shows#^ac-unhidden-section-returns|un-hiding restores it]]
  ```

  A second section lists orphans, stale markers and duplicates.
- Because `trace.md` links to the requirement, **the Backlinks pane of FR-011
  shows its delivery lines** with context. That is the per-page view, with no
  plugin. Search works too: `path:_system/trace "failing"`.
- The graph view gets a hub node `trace`; filter it out with `-path:_system`.

### Visibility on the dashboard

The dashboard container mounts `wiki/`, `_system/adr`, `raw/sources` and the
config files. It sees neither the checks nor `.git`, and cannot run evals. So
it does not compute anything; it reads `_system/trace.json`:

- one more read-only mount in `compose.yaml` (`/config/trace.json`).
  `dashboard.sh` must create an empty file first; Docker turns a missing
  bind-mount source into a directory;
- a **Delivery** panel on each requirement page: the criteria with their state;
- a badge on each backlog item (`2/3`) in the backlog and story map;
- one **Delivery** list: everything failing, stale, orphaned, planned;
- `render_markdown` strips ` ^ac-…` from displayed text (it is metadata, and
  FR-013 wants metadata hideable anyway);
- if `trace.json` is missing or old, the panel says "no trace run yet" or
  "trace from <date>". It never shows a guess.

### What this does not touch

- `status` — unchanged in meaning; the loop never writes it.
- Frontmatter — no new field on any content type.
- The ad-hoc `implemented` tag and `[!done] Implemented` callout on FR-011 —
  removed, replaced by the computed state (see Bootstrap).

## The five scenarios

### 1. A criterion or step is added to an implemented requirement

FR-011 is verified 2/2. A clarify session adds a third criterion: "Given a
hidden section, when the facilitator un-hides it, then it reappears for every
viewer."

- Clarify writes the bullet without an anchor. Next `make trace`: FR-011 shows
  "2/3 verified, 1 untraced". The dashboard badge drops from `2/2` to `2/3`.
  Nobody had to remember that FR-011 was "done".
- Implement on FR-011: the plan anchors `^ac-unhidden-section-returns`
  (anchor commit to `main`), proposes a test in `test_dashboard_config.py`
  that writes `hidden: [C4]`, then `hidden: []`, and expects the Stakeholders
  section (C4) back on its area page. The plan expects it to **pass at once**, because un-hiding is just an
  empty hide list. It does pass. No product change; the PR only adds a check.
  The log says "already met, now verified".
- Use case variant: a step is inserted between steps 3 and 4. Visible step
  numbers shift, anchors do not, so all existing checks stay valid. The new
  step is untraced until implement anchors it. The tracer does not catch
  prose like "extension 4a" that now points at the wrong step number — that is
  inspect's job.
- Variant: an existing criterion is reworded instead. Its fingerprint changes,
  the check becomes **stale**. Implement (or the human) re-reads criterion and
  check, adjusts the check if needed, runs it, and runs `trace sign`. The PR
  lists every re-signed anchor; that list is what the human reviews.

### 2. An implemented use case is split in two, no change in behaviour

Assume UC-001 "Capture a meeting transcript" has twelve steps, all anchored
and verified, and is split for readability into UC-001 "Prepare a meeting
source" (steps 1–5) and UC-002 "Capture a prepared source" (steps 6–12).

- The steps are cut and pasted with their anchors. Markers name anchors, not
  pages, so **no check changes**. Next `trace scan` finds each anchor on its new
  page; `trace.md` links follow; the dashboard shows UC-001 5/5 and UC-002 7/7.
- If the split also rewords steps, those fingerprints change and the checks go
  **stale**. Since behaviour did not change, `trace run` keeps them green, and
  the split's PR (or commit, for a draft page) ends with `trace sign` on the
  stale anchors. The human sees the list of re-signed criteria.
- If a step is needed in both use cases (for example "the system records
  provenance"), copying it copies its anchor and the tracer reports a
  **duplicate**. Either one copy gets a new anchor (then it is unchecked until
  a check names it too, usually by adding a second marker to the same check),
  or one use case refers to the other instead of repeating the step.
- Risk: if someone retypes a step instead of moving it, the anchor is lost.
  The old check becomes an **orphan**, the new line is **untraced**. The
  tracer can pair them when the fingerprint of the orphan's marker equals the
  fingerprint of an untraced line, and proposes the anchor back. It does not
  apply it on its own.

### 3. An implemented requirement is no longer needed

Say the team drops FR-011 (configurable dashboard sections).

- The human decides it in clarify. Deprecating is a status change, so it is a
  PR the human merges (commit policy); with the 2026-10-12 decision that all
  content stays draft, deleting the page is the likelier path. Either way the
  trace reacts:
  - page **deprecated**, checks still there and passing → listed as
    "verified but deprecated": still built, no longer wanted;
  - page **deleted**, checks still there → its checks become **orphans**.
- Implement on FR-011 in **retire** mode: the plan lists the checks that
  verify FR-011's anchors (from the trace), the code they exercise (the
  Configure dialog, the hide list, `_system/dashboard.yaml`, the read-write
  mount), and every check of *other* criteria that touches the same code. The
  human approves. The AI removes code and checks, runs all remaining checks;
  green proves nothing else relied on the removed code.
- ADR-0033 decided the hide list. The trace does not know ADRs, so
  superseding ADR-0033 is listed in the plan by hand.
- Limit: the trace finds leftover implementation only where a check pointed at
  it. Code that no check ever exercised for FR-011 stays, silently.

### 4. Once arc42 exists: a component is refactored, or split in two

Assume FR-007 is done and `Dashboard` is a level-1 building block with a page,
a responsibility statement and requirements linked to it (FR-005).

- **Refactor inside the component** (e.g. `app.py` split into modules): no
  criterion changes. The plan says "no criterion: refactor" and expects the
  trace to be identical before and after. The PR shows "trace diff: none" as
  the evidence that behaviour did not change. Checks that call internals
  directly (several dashboard tests import `app` functions) may need to
  follow the new module names; their markers move with them.
- **Split into two components** (e.g. `Dashboard Web` and `Projections`):
  - Checks may move into two test folders. Markers move with them; the trace
    does not change. `wiki.yaml` gets the new check roots.
  - The building block pages: if the responsibility lines are anchored
    (stage 1, see below), they move to the two new pages like the use-case
    steps in scenario 2.
  - Requirements linked to `Dashboard` (FR-005) must be re-linked to one of the
    two. Stage 0's tracer says nothing about that; it is arc42 bookkeeping, and
    FR-008's second criterion expects the plan to cover it once a plan skill
    exists. Stage 1 could help: map each check root to a building block in
    `wiki.yaml`, and flag a requirement whose checks live in a block it is not
    linked to.
- What this approach does well here: tests check behaviour, not structure, so
  a pure refactor is cheap to prove. What it does not do: say anything about
  the structure itself unless someone writes architecture checks (fitness
  functions).

### 5. The vault is not under git

What still works, unchanged: anchors, fingerprints, markers, `trace scan/run/sign`,
`trace.md`, `trace.json`, the dashboard panel, `judged.md`, `(planned)` flags,
and the log entry as the record of what changed for which criterion.

What is lost:

- the PR as delivery and as the record of approval — the approved plan goes
  into the `_system/log.md` entry instead, and approval stays in chat;
- `git revert` — the log entry's file list is the only way back;
- commit trailers — horizontal traceability is only the log;
- the anchor commit's protection against parallel work — without branches,
  parallel implement runs in one vault are unsafe anyway.

If the vault is synced by other means (Obsidian Sync, a cloud drive),
`trace.json` and `trace.md` should be excluded from sync; they are per-machine
output and would produce conflict copies.

Verdict: the trace works without git; the review trail moves to the log.

## Not in stage 0

- Anchors on quality-requirement scenarios (the response measure is an ideal
  check target), on feature success metrics (FR-006's metric is checkable), on
  building block responsibilities, on ADR lines (ISS-018).
- Architecture fitness functions (e.g. "the dashboard mounts `wiki/`
  read-only" as a rule check on `compose.yaml`).
- Mapping check roots to building blocks; comparing declared FR→block links
  with where the checks live.
- Coverage measurement to answer "which code serves this criterion"
  automatically.
- Browser tests for visual criteria (FR-012, FR-013); they stay judged.
- Running evals from the tracer, or in CI. Any CI at all.
- Anchoring at capture time. Stage 0 anchors lazily, during implement.
- Mutation testing or any check of how strong a check is.
- Stripping markers from product files on export (see Open questions).
- Starting implement from the dashboard.

## Bootstrap

Built by hand first, and from the first step it traces itself.

1. **Capture this source** (grilled, as always). Expected output: one FR for the
   implement loop with acceptance criteria, glossary terms for *acceptance
   check*, *criterion anchor* and *delivery state*, an activity model
   ACT-004. Anchor the new FR's criteria by hand.
2. **PR 1 — schema.** One ADR ("delivery state is a projection from check
   markers onto criterion anchors"); `CLAUDE.md`: implement in the loop list
   and two rows in the commit-policy table (anchor commit → `main`; implement
   run → PR); `_system/workflows/implement.md`; one sentence in `capture.md`
   about preserving anchors; a comment in `_templates/functional-requirement.md`
   and `_templates/use-case.md` showing an anchored line; `.gitignore` for
   `trace.json` and `trace.md`.
3. **PR 2 — tracer.** `_system/scripts/trace.py` and its test
   `test-trace.py`, whose test functions carry `verifies:` markers to the
   implement FR's criteria. `checks:` in `_system/wiki.yaml`. The first
   `make trace` verifies the tracer's own criteria.
4. **Backfill FR-011** (wiki edit, `main`, plus marker comments in existing
   tests via PR). Anchor its two criteria. Mark
   `test_hidden_section_and_area_leave_nav_and_footer` and
   `test_write_is_in_place_and_round_trips`. Here the first honest finding
   shows: the first test checks that the section leaves the nav, not that "its
   route and search hits remain". Either the test gets the missing assertions,
   or the marker would claim more than the test proves. Remove the
   `implemented` tag and the `[!done]` callout.
5. **PR 3 — skill.** `.claude/skills/implement/SKILL.md` and `evals/evals.json`.
   The evals carry markers to the implement FR's behavioural criteria (e.g.
   "no deliverable is changed before the plan is approved").
6. **PR 4 — dashboard.** Mount, loader, panel, badge, list, anchor stripping,
   with a test.
7. **First real use:** implement FR-007 (level-1 building block view) and then
   FR-005, which together make FR-006's arc42 schema. FR-006 itself has no
   criteria; it rolls up from its children.

## Open questions

1. **Vocabulary.** "Check" collides with inspect's "Checks" and with ISS-009's
   open naming of rules/guardrails. Proposal: *acceptance check* for what this
   loop writes, and leave "rule/guardrail" to inspect.
2. **Who anchors?** Lazily in implement (stage 0) leaves most criteria
   "untraced" in reports for a long time. Anchoring at capture would make the
   reports complete but adds noise to every capture.
3. **Markers in product files.** The dashboard tests ship with the product
   (ADR-0031), and their markers name Systems42's own criteria. ADR-0028 says
   product files must stay free of Systems42-specific content. In a spawned
   project the markers are inert (its `wiki.yaml` does not list those roots),
   but they are still there. Accept, or strip on `new`/`sync` (which then
   confuses `harvest`)?
4. **Eval pass threshold.** Evals are nondeterministic. How many runs, which
   model, which pass rate count as "verified"? Same question as ISS-007.
5. **Does judged count as implemented?** Stage 0 says yes, shown separately.
   The alternative is that only machine checks count, and judged criteria
   never reach "implemented".
6. **One-off criteria.** FR-009's "when this feature ships, existing ADRs have
   been reviewed" is true once, not a lasting property. Judged once, then
   what — is the check retired after the release?
7. **Commit `trace.json` or not?** Ignored (proposed): no merge conflicts, but
   every machine must run `make trace` before the dashboard shows anything,
   and a PR reviewer sees only the trace diff the AI pasted.
8. **An approved plan not yet started** leaves no file trace. Should the plan
   commit the `(planned)` checks straight away, even as an empty PR?
9. **Extra key in `evals.json`.** Does skill-creator tolerate a `verifies` key
   on an eval? Needs a try before PR 3.
10. **Status gate.** Proposal: none; implement runs on draft requirements, as
    everything is draft for now. Is that agreed?

## Self-assessment

| Aspect | Assessment |
|---|---|
| New content types | **0.** Checks are files next to the deliverables, not wiki content. |
| New template fields | **0 frontmatter fields.** One body convention (`^ac-` block IDs on checkable lines), shown in 2 templates (FR, use case). One config key (`checks:` in `_system/wiki.yaml`). One marker grammar in check files. One new file, `_system/checks/judged.md`. Two git-ignored generated files. |
| New ADRs | **1** (delivery state as projection from markers onto anchors, incl. the dashboard mount). Plus a `CLAUDE.md` commit-policy amendment, by PR, no own ADR. |
| Scenario 1 — criterion added | Handled well. The new line shows as untraced at once, the requirement drops from 2/2 to 2/3 without anyone remembering. Reworded criteria show as stale. |
| Scenario 2 — use case split | Handled well. Anchors move with the lines, markers name anchors only, so no check changes. Rewording needs `trace sign`; duplicated steps need a decision. Lost anchors are detected and a re-attach is proposed. |
| Scenario 3 — requirement dropped | Handled partly. Leftover checks show up (deprecated-but-verified, or orphan), and the remaining checks prove the removal broke nothing else. Code without a check is invisible; ADRs are outside the trace. |
| Scenario 4 — component refactored / split | Refactor: handled well (trace identical = no behaviour change). Split: the trace survives, but it says nothing about the structure; re-linking requirements to blocks is left to arc42 bookkeeping until stage 1. |
| Scenario 5 — no git | **Works.** Anchors, markers, tracer, Obsidian page and dashboard read files only. Lost: PR, revert, commit trailers; the review trail moves to `_system/log.md`. |
| Works without git? | Yes, fully for the trace; delivery and review fall back to the log. |
| Effort to build stage 0 | Medium. Tracer about 300 lines of Python plus its test; skill and workflow about 250 lines of prose plus 5–8 evals; dashboard about 150 lines plus a test; ADR, templates, `CLAUDE.md`; FR-011 backfill. Roughly 2–3 days with AI help, half of it on evals and dashboard. Evals cost tokens on every skill change. |
| Fit with the wiki's conventions | Good: delivery state is a projection (ADR-0018) and never stored; `status` untouched; no new type or field; anchors are native Obsidian links and independent of requirement IDs, so whatever ISS-017 decides, the trace survives. Weaker: markers in code are bare references Obsidian cannot see (mitigated by the generated `trace.md`); markers in product files are Systems42-specific content (ADR-0028); "check" collides with inspect's vocabulary (ISS-009); anchors are a discipline capture must keep. |
| Biggest weakness | Most of what Systems42 delivers is prose for an LLM (skills, workflows) or visual (dashboard). A rough hand count over the 68 current acceptance criteria: about a third can get a deterministic test or rule, about two fifths only a skill eval, and about a fifth only a human judgement. For evals, "verified" means "passed k of n runs on date D with model M"; for judged criteria it means "someone said so on date D", which is a dated tag with extra steps. The clean pass/fail promise of tests-as-trace holds for the smallest share of this product. Second weakness: tests prove criteria, they do not say which files were changed for a requirement; that horizontal trace falls back to the log and git. |
