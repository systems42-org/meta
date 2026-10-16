Implement — spec as source (regenerate)

Draft of a fourth loop, next to capture, inspect and clarify. One of several
competing designs for the same loop; this one is "spec as source": deliverables
are generated from their requirements, not edited in increments. Status: draft
for judging, not captured.

---

## Why

Systems42 has three loops that move knowledge into and around the spec
(capture, inspect, clarify). Nothing moves it out again into the product: the
skills, workflows, templates, scripts and dashboard code that this repository
ships. Today those are written by hand, next to the wiki, and the link back is
ad hoc: FR-011 carries a tag `implemented` and a `> [!done] Implemented`
callout that nobody checks. GOAL-004 ("Specification and code in sync") asks
for the opposite: changes land in the spec first, and the code follows.

Most of what Systems42 ships is prose read by an LLM: a SKILL.md, a workflow, a
template. Prose like that is not so much "written against" a requirement as
compiled from it. So the idea here is to take that literally:

- A deliverable, or a marked region of one, is **generated** from a named set
  of requirements plus a short design note, and carries a **stamp** saying so.
- The stamp holds a **fingerprint** of the requirement text it was generated
  from. "Implemented" means: generated from the current text. "Outdated"
  means: the fingerprint no longer matches.
- Changing a requirement means **regenerating** its deliverables, not patching
  them. Dropping a requirement means regenerating without it, or deleting.
- Generated regions are not edited by hand. A hand edit is drift, and the
  stamp makes it visible.

This is the same family as spec-as-source tools outside this repo. Tessl marks
generated code as derived from a spec and steers changes back into the spec;
Kiro chains requirements (EARS) → design → tasks, where each task cites the
requirement it serves. Neither fits as-is: our "spec" is a wiki of stories,
use cases and EARS sentences written for humans, and our "code" is mostly
prose. What we take from both: the spec is the thing you edit, there is a
design layer between requirement and output, and the link is checked by a
tool, not by memory.

The design layer is the uncomfortable part, so it goes up front. Requirements
alone do not determine a deliverable. The capture skill has an argument
resolution table and a list of red flags that come from experience, not from
any FR. To regenerate a deliverable you need the requirements **and** the
design decisions that shaped it. This draft keeps those in a small page per
deliverable, a **recipe**. The deliverable is a function of (requirements +
recipe + generator). Everything else in this draft follows from that.

---

## The loop

> Humans pick requirements and trigger the AI to build them.
> 1. The AI plans which deliverables to generate or regenerate, as recipes.
> 2. The human approves the plan.
> 3. The AI generates, checks the acceptance criteria, and stamps the result.
> 4. The result goes back through a PR; the trace is the stamp.

A skill `/implement` runs it; the procedure lives in
`_system/workflows/implement.md`.

### Step 1 — Pick

The human names one or more items: a story (`FR-007`), a use case, an EARS or
prose requirement, or a feature/epic, which expands to its children via
`parent:`. Or the human picks from the "outdated" / "planned" list that
`trace.py check` prints (see Traceability model). Glossary terms, issues,
stakeholders and goals cannot be picked; they are inputs, not things that get
built.

If an item is not buildable as written (no acceptance criteria, fails
[[INVEST]], open issues on it), the AI says so and puts the questions to the
human first (`grilling`), exactly as capture does. Only unanswered questions
become Issues. A requirement is not implemented around a gap.

### Step 2 — Plan

The AI reads `CLAUDE.md`, the picked items in full, the constraints and
quality requirements they link, the anchors they cite, and every existing
recipe that already lists them (`trace.py check --for FR-007`). Later, once
arc42 exists, also the building blocks they are linked to (FR-005, FR-008).

It proposes a plan in chat, as a set of recipe changes:

- **New recipes**: target file or region, the requirements it is generated
  from, a design note (structure, conventions, interfaces to other
  deliverables — whatever the requirements do not say), and an acceptance
  check: for every acceptance criterion of every `from:` requirement, how it
  will be checked (a test, a dry run, a review), or `deferred`.
- **Regenerations** of existing recipes whose fingerprint no longer matches.
- **Retirements**: recipes whose requirements are gone.
- **Mode** per recipe: *anchored* (the previous output is given to the
  generator as a reference to keep stable what did not change) or *clean*
  (generated from spec and recipe alone).
- **Untraced glue**: edits outside any generated region the change needs
  (e.g. registering a route in `app.py`). Named in the plan, so nothing hides.

### Step 3 — Approve

The human approves, edits or rejects the plan. Approval is a human act in chat
(CON-001); there is no approval field. On approval the AI writes the recipe
pages (new or changed, `status: draft`, not yet stamped) and commits them to
`main` with a log entry `## [YYYY-MM-DD] implement | plan RCP-… (FR-…)`.
That commit is what makes an item "planned" for everyone else.

### Step 4 — Generate

On a branch, for each recipe, the AI writes the region between its markers
(or the whole file) from the `from:` pages and the recipe, in the chosen mode.
It does not edit generated regions of other recipes. Glue outside regions is
limited to what the plan named.

### Step 5 — Check

The AI runs each acceptance check from the recipe: the dashboard tests and
contract tests (`test_template_contract.py`, `test_skill_contract.py`),
`test-new-project.sh` where the export is touched, a dry run of a skill on a
file in `raw/examples/`, or a written review. Each AC ends as `pass`, `fail`
or `deferred`, with the evidence (command and output, or the dry-run excerpt).
A fail goes back to step 4, or to step 2 if the recipe is wrong.

### Step 6 — Stamp

`_system/scripts/trace.py stamp RCP-…` computes the fingerprints and writes
them into the marker in the deliverable and into the recipe's frontmatter.
The script does it, never the LLM: models do not compute hashes reliably, and
a stamp written by hand is a claim, not a measurement.

### Step 7 — Link back and deliver

Requirement pages are **not** edited. The link lives on the recipe (`from:`),
the more specific side, as ADR-0018 asks; the requirement's view is a
projection (Obsidian backlinks, dashboard badge). FR-011's ad hoc tag and
callout are retired by this loop.

The AI adds the recipe to `_system/index.md` (new "Recipes" heading), appends
`## [YYYY-MM-DD] implement | RCP-… (FR-…)` to `_system/log.md` with the AC
results, deferred ACs and untraced glue, and opens **one PR** with the
deliverables, the stamped recipes, index and log. The PR body carries the AC
table and the before/after output of `trace.py check`. Deliverables are
product files (`.claude/`, `_system/`, `_templates/`), which the commit policy
routes through a PR anyway. The human reviews the diff and merges.

### Commit policy fit

| Change | Delivery |
|---|---|
| Approved plan: new/changed recipe pages, unstamped, `draft` | Commit to `main` (draft wiki pages) |
| Generated deliverables + stamped recipes + log/index | **PR**, merged by the human |
| ID rename restamp (scenario 13) | Commit with the rename itself |

Status is untouched throughout. A recipe's `status` is the maturity of the
recipe text, like any page; the team decision of 2026-10-12 (everything stays
draft for now) does not interfere, because implementation state is derived,
never stored in `status`.

---

## Traceability model

### Three things

1. **Recipe** — new content type, `wiki/recipes/RCP-NNN-<slug>.md`. One per
   deliverable or per coherent set of regions. Frontmatter (type-specific):

   ```yaml
   target: [".claude/skills/implement/SKILL.md"]   # path, or path#part for a region
   from: ["[[FR-029-…]]", "[[FR-030-…]]", "[[CON-001-human-decides-agent-proposes]]"]
   fingerprints: ["FR-029 3f9a12c0", "FR-030 77b0c1de", "CON-001 0a1b2c3d", "RCP-003 e4f5a6b7"]
   ```

   `from:` takes any page the deliverable is derived from: requirements of any
   notation, constraints, quality requirements, activity models, ADRs.
   `fingerprints:` is empty until the first stamp. The recipe fingerprints
   itself too (last entry), because a change to the design note changes the
   output just as much as a change to a requirement.

   Body: **Purpose** (one line) · **Design** (what the generator needs that the
   requirements do not say) · **Inputs not fingerprinted** (anchors, sibling
   deliverables to stay consistent with) · **Acceptance check** (table: AC →
   check → `deferred`?) · **History**.

2. **Marker** — a comment in the deliverable that opens and closes a generated
   region. In Markdown, HTML and Jinja-in-HTML:

   ```
   <!-- s42:generated system=Systems42 recipe=RCP-003 from=FR-029,FR-030,CON-001 spec=fp1:9c1e44a0 out=5b20aa17 date=2026-10-20 -->
   …generated text…
   <!-- s42:end recipe=RCP-003 -->
   ```

   `# s42:generated …` / `# s42:end …` in Python, bash and YAML;
   `{# … #}` in Jinja. `part=<name>` when one recipe owns several regions.
   Whole-file deliverables use `scope=file` and no end marker; the marker sits
   on the first line the format allows (after the frontmatter of a SKILL.md or
   a template). `spec` is the hash over the recipe's fingerprint list; `out` is
   the hash of the region's content as generated. JSON cannot carry comments
   and is not supported in stage 0.

   `s42:adopted` instead of `s42:generated` marks a region that was stamped
   from existing content without being generated (scenario 15). Same fields;
   honest about what happened.

3. **Script** — `_system/scripts/trace.py`, about 250 lines of Python,
   deterministic, no git needed:
   - `stamp RCP-…` (and `stamp --adopt`): compute and write fingerprints.
   - `check [ID]`: compare everything, print a table, exit non-zero on drift.
   - `restamp`: rewrite IDs in markers after a rename, hashes unchanged.

   The normaliser lives in `_system/apps/dashboard/fingerprint.py`, so the
   dashboard image (built from that directory) and `trace.py` share one copy.
   A contract test checks it against fixtures, in the style of the existing
   contract tests.

### Fingerprint rules (fp1)

The fingerprint of a page covers its **normative text** only, so link edits,
priority changes and open points do not outdate deliverables:

1. Title plus body; frontmatter otherwise ignored (`parent:`, `priority:`,
   `order:`, `related:`, `status:`, `updated:` never count).
2. Drop the `## Hierarchy` and `## History` sections, every `> [!note]` and
   `> [!done]` callout, and HTML comments.
3. Wikilinks → their display text; then every ID token
   (`FR-005`, `FR-DASH-007`, `RCP-003`) masked as `#`. Renumbering does not
   change a fingerprint (scenario 13).
4. Collapse whitespace; sha256; first 8 hex digits.

The `fp1:` prefix versions the rules. Changing them later is a deliberate,
repository-wide restamp, not a silent mass "outdated".

### States

Per **requirement**, derived, never stored:

| State | Meaning |
|---|---|
| — | no recipe lists it |
| planned | a recipe on `main` lists it, not yet stamped for it |
| generated | every recipe listing it is stamped with its current fingerprint (and the recipe's own) |
| outdated | some recipe's stamp for it, or the recipe's own text, no longer matches |
| partial | generated, but its recipe defers some of its ACs |

A feature or epic rolls up its children via `parent:`. "Generated" is
deliberately not called "done": it says *from which spec* the deliverable was
made, not *that it works* (scenario 16).

Per **deliverable region**, from `trace.py check` only (the dashboard cannot
see deliverables):

| Flag | Detected by |
|---|---|
| hand-edited | region content ≠ `out` |
| stale stamp | marker `spec` ≠ recipe's current stamp (code reverted or replaced alone) |
| moved / missing | recipe `target` and marker location disagree, or no marker found |
| orphan marker | marker names a recipe that does not exist here |
| upstream | marker's `system=` is not this vault's `system_name` (scenario 14) |
| orphan file | product file (ADR-0031 allow-list) with no marker |

### Horizontal traceability

"What was changed because of FR-007?" is answered from the recipe edges: every
recipe with FR-007 in `from:`, their targets and regions. Over time, the
`implement | …` entries in `_system/log.md` (and with git, the recipe's file
history and the PRs) give the sequence. The granularity is the **region**: if
a region is generated from FR-005 and FR-007, nothing says which lines come
from which. That is the price of generating instead of editing.

### Visibility

**Obsidian** (no Dataview): recipes are ordinary pages in `wiki/recipes/`.
`from:` links put recipe ↔ requirement edges in the graph; a requirement's
backlinks pane lists its recipes ("generated into"). An empty
`fingerprints:` in the properties panel means planned. Freshness needs a
hash, so Obsidian alone cannot show "outdated": the `terminal` plugin runs
`python3 _system/scripts/trace.py check`. Markers are HTML comments, visible
in source mode only; `.claude/` is hidden in Obsidian anyway.

**Dashboard**: it mounts `wiki/` and `_system/adr`, which is all it needs to
compute requirement states, because both the recipes and their `from:` pages
are mounted. Stage 0 adds: a load of `wiki/recipes/`, an "Implementation"
line on the FR detail page (state + recipe links + targets as text), a badge
on story-map nodes, and recipe pages through the generic detail view. No new
section, so no amendment to ADR-0033's catalog. The dashboard **cannot** see
the deliverables (no mount of `.claude/`, `_templates/`, the rest of
`_system/`) and so cannot show hand edits or reverts of the deliverable
alone; it says "deliverables not checked here, run trace.py". Nothing it shows
needs `.git`.

---

## The 16 scenarios

Running example, all hypothetical IDs: the implement loop has been captured
as FR-029/FR-030. FR-007 ("Record the level-1 building block view") is built
by three recipes: RCP-004 → `_templates/building-block.md` (whole file),
RCP-005 → `CLAUDE.md#content-types` (one table row region), RCP-006 → the
dashboard Building Block View (`app.py#bbv` region + `templates/bbv.html`).

### 1. A step or acceptance criterion is added

Capture adds a third AC to FR-007 ("a building block carries a block code",
from FR-020). FR-007's normative text changes, so its fingerprint changes.

- `trace.py check` and the dashboard show FR-007 **outdated**, with RCP-004,
  -005, -006 listed. Nobody has to remember that FR-007 was built.
- The human runs `/implement FR-007`. The plan: regenerate the three recipes,
  anchored; extend RCP-004's acceptance check with the new AC (checked by
  `test_template_contract.py`, since `app.py` must parse the new field). The
  recipe text changes → committed to `main` → FR-007 stays outdated, now
  with a fresh plan.
- Generate, check, stamp, PR. After merge: FR-007 **generated**.

Breaks: the generator gets the full current FR-007, not the diff (without git
the old text is gone, and the approach does not need it). It relies on
anchored mode to leave the untouched parts alone. A typo fix in the AC
outdates all three recipes too; an anchored regeneration with an empty diff
then confirms it cheaply, but it is still an LLM run per typo.

### 2. An implemented use case is split into two

UC-003 "Capture a meeting transcript" (built by RCP-010 → a skill) is split
into UC-003 (prepare) and UC-011 (capture), same behaviour.

- UC-003's text shrank → fingerprint changed → RCP-010 **outdated**. UC-011
  is listed by no recipe → state "—".
- The plan: add UC-011 to RCP-010's `from:`; regenerate anchored. The
  regenerated skill should come out (nearly) identical. **The diff is the
  equivalence check**: an empty or cosmetic diff confirms "no change in
  behaviour"; a material diff says the split was not neutral, or the recipe
  leaned on wording that moved.
- After merge: both UCs **generated**, one recipe.

Breaks: with a non-deterministic generator, a material diff cannot tell "the
split changed meaning" from "the model wrote it differently today". The human
reads the diff either way. There is no stamp-without-regenerating path for
wording changes, by design (it would be a claim, not a measurement).

### 3. An implemented requirement is no longer needed

FR-013 ("Hide cross-references and metadata", built by RCP-012 → a region in
`app.py` and a toggle in `base.html`) is dropped.

- The human deprecates it (PR, human promotes/demotes) or deletes the page.
- `trace.py check`: RCP-012's `from:` points at a deprecated page or a
  dangling link → **outdated, source withdrawn**.
- `/implement` on RCP-012: the plan proposes to retire it. Since FR-013 was
  its only `from:`, the regions are deleted (markers and content), any glue
  that called them is listed as untraced glue to remove, and RCP-012 goes to
  `deprecated` (IDs are never reused). If the recipe had other `from:` pages,
  it would be regenerated without FR-013 instead.
- PR with the deletions. After merge: no marker, deprecated recipe; the
  dashboard shows FR-013 deprecated with "retired: RCP-012".

Breaks: glue outside regions (a call site, a CSS class, a help page sentence)
is not traced; the plan finds it by search, not by the model.

### 4. Refactoring or splitting a component

With arc42 in place, the Dashboard building block is split into "Dashboard
core" and "Tiles"; the Building Block View code (RCP-006) moves from `app.py`
into a new `tiles.py`.

- **Pure move.** Someone cuts the region, markers included, into `tiles.py`.
  Content unchanged, so `out` still matches; `check` reports **moved**
  (target says `app.py#bbv`, marker found in `tiles.py`). Fix: update
  `target:` in RCP-006. `target:` is frontmatter, not part of the recipe's
  fingerprint, so nothing outdates and no regeneration is needed.
- **Real refactor** (changing how the region is structured). In this approach
  that is a change to the **recipe's design note** ("lives in `tiles.py`,
  uses the tile macro"), not to the requirement. Edit RCP-006 → outdated →
  regenerate → PR. With FR-008 in place the recipe would also cite the
  building block, and the plan would update the building block view.

Breaks: refactors done by hand inside generated regions fight the model:
they show as hand-edited and get lost on the next regeneration unless they
were put into the recipe. A split that cuts one region into two files breaks
the markers (start without end); `check` catches it, a human repairs it.

### 5. The vault is not under git

Everything the state depends on is in files: the recipe pages, the markers,
the pages they fingerprint. `trace.py` reads no git. So planned / generated /
outdated, hand edits, moves, orphans and upstream regions all work.

What is lost: the PR as delivery and review (the AI delivers into the working
tree and the human approves in chat; the log entry is the record); revert
(scenario 7); history of "what was changed because of FR-007" beyond the log;
the spec-first ratio (scenario 15). The "trace and code change together"
property survives only as "one `stamp` writes both".

### 6. Code changes outside the loop

**a) A hotfix inside a generated region.** Someone fixes a bug in the
generated part of the capture skill by hand. `out` no longer matches →
**hand-edited**. `check` exits non-zero. The human chooses:
- put the fix where it belongs (the requirement, via capture, or the recipe's
  design note), then regenerate; the fix comes back through the spec, or
- move the fixed lines out of the region (hand-written zone, untraced), and
  regenerate the region clean.
Leaving it means the next regeneration silently reverts the fix; the flag
exists to stop exactly that.

**b) Another session regenerates** without updating the recipe (or the
recipe without the deliverable): marker `spec` ≠ recipe stamp → **stale
stamp**.

**c) A change outside every region breaks the region's behaviour** (a helper
it calls, a CSS class it uses). Nothing in the stamp notices. Only re-running
the acceptance checks does. The state stays "generated", which is true (it
was generated from the current spec) and misleading (it no longer works).

### 7. A merged change is reverted

`git revert` of the PR that generated RCP-006. The PR carried both the
deliverable and the stamped recipe, so the revert restores **both**: the old
region (or none) and the old `fingerprints:`. The state falls back to what it
was before: **planned** (first generation reverted) or **outdated** (the
requirement has moved on since the earlier stamp). The trace does not keep
saying "implemented"; the main point of keeping stamp and code in one commit.

If only the code is reverted (a `git checkout` of one file, or a partial
revert), the old marker's `spec` disagrees with the recipe → **stale stamp**,
or no marker → **missing**. Both visible in `check`, not on the dashboard.

Breaks: reverting the *capture* commit that changed a requirement is
harmless (the fingerprint returns to the stamped value: generated again).
Reverting the plan commit on `main` while the PR is open leaves the PR
stamping a recipe that no longer exists on `main` → orphan marker after
merge, caught by `check`.

### 8. Partial delivery

**Some ACs of one story.** Regeneration is all-or-nothing per recipe, and a
fingerprint covers the whole requirement, not single ACs. Two ways:
- Preferred: split the story ([[INVEST]], Small) through capture. Then each
  part is a requirement of its own and is generated or not (scenario 2).
- Fallback: the recipe's acceptance check marks the missing ACs `deferred`.
  The requirement shows **partial**; the dashboard reads the deferred rows
  from the recipe body (it already parses labelled body parts).

**A feature over several PRs.** FR-006 (feature) has children FR-005,
FR-007, FR-008, each with its own recipes. Each PR generates some of them;
FR-006 rolls up as "1 of 3 generated, 1 planned". No special mechanism.

Breaks: a deferred AC inside a generated region is invisible in the
deliverable itself; a later anchored regeneration may or may not add it, so
the recipe must say explicitly "do not implement AC 3 yet".

### 9. The requirement is edited while its change is approved but not merged

The PR for RCP-004 is open. Meanwhile a capture on `main` edits FR-007.

- The branch stamped against the old FR-007 text. Once `main` is merged into
  the branch (or the PR merges), `trace.py check` on the result shows FR-007
  **outdated** immediately. The stale plan is detected by construction; no
  one has to notice.
- The human chooses: update the branch from `main` and regenerate before
  merging (anchored; the fresh spec is the input), or merge as is and leave
  FR-007 visibly outdated for the next run.
- If the capture also changed what the plan assumed (a new AC that needs a
  different design), the recipe is revised first: back to step 2.

Breaks: nothing enforces running `check` before merge in stage 0. Without
it, a stale stamp merges and shows up as "outdated" afterwards, which is
still correct, just late.

### 10. Two parallel changes

**Same file, different regions.** Branch A regenerates RCP-005
(`CLAUDE.md#content-types`), branch B adds a region for RCP-020 elsewhere in
`CLAUDE.md`. Different regions, git merges them.

**Same region.** Both regenerate RCP-005 from different spec states → text
conflict inside the region. Spec as source helps here: **do not merge
generated text by hand**. Take either side, merge the *spec* (the wiki pages,
which conflict or not on their own), and regenerate RCP-005 once from the
merged spec. The conflict in the output is resolved by recompiling.

**Same requirement.** A regenerates from FR-007, B edits FR-007 (a capture).
Merge order does not matter for correctness: whatever is merged last, `check`
compares the stamp with the merged text and says generated or outdated.

**ID collisions (ISS-017).** Both branches create `RCP-021`. The new type
adds one more ID sequence to collide. `check` reports two recipe files with
the same ID, and markers that point at the "wrong" one, but resolving it is
the same manual renumbering as for any other type (plus `restamp`). An
alternative, recipes named by their target path instead of a number, would
collide only when two branches plan the same deliverable, which is a real
conflict anyway; left open (Open questions).

### 11. Cross-cutting

**One quality requirement, many files.** QR-003 ("skills state their gates
up front") shapes every SKILL.md. Each skill's recipe lists QR-003 in
`from:`. Editing QR-003 outdates all of them; `/implement QR-003` plans N
regenerations. Correct, and expensive: one sentence changed, N LLM runs, N
diffs to review.

Constraints that apply to *everything* (English only, ADR-0005; no
project-specific prose in product files, ADR-0028) are not listed per
recipe. They are **standing inputs** of the generator, named in the implement
workflow itself. A change to a standing input is a human decision ("regenerate
all?"), not an automatic mass outdate.

**One file, many requirements.** `CLAUDE.md` serves almost every schema
requirement. It is cut into regions, each with its own recipe; the hand-written
remainder stays untraced. A region generated from five requirements outdates
when any of the five changes, and cannot say which of its lines came from
which.

Breaks: the whole-requirement granularity. A cross-cutting requirement
produces churn; a region with many sources gives coarse traceability. Per-AC
fingerprints would help and are left for later.

### 12. Two requirements are merged into one

FR-005 and a near-duplicate FR-031 are merged into FR-005; FR-031 is
deprecated (or deleted).

- FR-005's text changed → outdated; FR-031 withdrawn → outdated, source
  withdrawn. If one recipe listed both, it is now listed against one live
  requirement; if two recipes targeted overlapping regions, the plan merges
  them into one and deprecates the other.
- Regenerate anchored. As in scenario 2, the diff is the check that nothing
  was lost.

Breaks: the same non-determinism caveat as 2. And if the two old recipes made
different design choices for the same behaviour, the merged recipe must pick
one; that is a design decision for the human, raised in the plan.

### 13. Re-parenting or re-numbering

**Re-parenting** (`parent:` changes, story moves to another feature): not in
the fingerprint. Nothing outdates; the roll-up on the dashboard moves with it.
Correct, because behaviour did not change.

**Move to another building block** (FR-021: `FR-DASH-007` → `FR-TILE-001`).
The move script rewrites inbound wikilinks in the vault, so recipe `from:`
follows. Fingerprints mask IDs, so they stay equal. Markers in the
deliverables sit outside the vault's link graph and still say `FR-DASH-007`;
`check` resolves the retired ID through the `aliases:` FR-021 puts on the
moved page and reports "retired ID in marker"; `trace.py restamp` rewrites the
IDs, hashes unchanged, deterministically. Best: the FR-021 move script calls
`restamp` itself.

If the move to another block also means the code should move (FR-008:
"placed in and named after that building block"), that is scenario 4: a recipe
change and a regeneration.

**ID scheme change** (global → block-scoped, FR-020): a mass rename, same
mechanism, one `restamp` over everything.

Breaks: depends on FR-021's `aliases:`, which the FR and UC templates do not
have yet. Without it, a renamed ID in a marker is an orphan marker until fixed
by hand. With ISS-017's "no IDs" option, markers would have to name
requirements by filename slug, which is what masking already assumes.

### 14. Export to a new project

`new-project.sh new` copies the allow-list: skills, workflows, templates,
scripts, dashboard. **Markers travel with them**; recipes (in `wiki/`) and
requirements do not.

- In the new vault, `trace.py check` sees markers with
  `system=Systems42` ≠ the new `system_name` → **upstream**: generated
  elsewhere, read-only here. That is ADR-0031 §5 in machine-readable form, and
  it is what spec-as-source wants anyway: a generated file is changed by
  changing its source, which lives upstream.
- The new project's requirements are not in any upstream trace, which is
  correct: they did not shape the product.
- If the project does deliberate method work on an upstream region and
  `harvest` brings the patch back, the patch shows up here as a hand edit
  (`out` mismatch). The finding goes into a requirement or recipe change here,
  and the region is regenerated; `sync` then ships it back.
- The project can run `/implement` for its own deliverables; its markers say
  its own system name, so the two never mix.

Breaks: capture copies templates into new pages. A template with a
`scope=file` marker would copy the marker into every new wiki page. Capture
(or the template) must drop `s42:` lines when instantiating; `trace.py`
ignores markers under `wiki/` as a safety net. Also: `system_name` is a
display name; two projects with the same name would be confused.

### 15. Code with no requirement behind it

Today **everything** is orphan: no product file has a marker. `trace.py check`
lists the product files from ADR-0031's allow-list without a marker, so the
orphan set is well defined (the allow-list is already the product boundary,
and it is tested).

Three ways out per orphan, the human's choice:
- **Generate**: write a recipe, clean-regenerate, compare with the existing
  file, keep what is better. Real proof, but risks losing hand-tuned prose.
- **Adopt**: write a recipe and `stamp --adopt` the existing content as is.
  The marker says `s42:adopted`. Traced and drift-protected from now on, but
  never proven reproducible; the first real regeneration is the proof.
- **Leave**: stays orphan, listed, honest.

FR-011's hide list (ADR-0033) is the first adoption candidate: one recipe,
regions in `app.py` (`dashboard_config`, `is_hidden`, `write_dashboard_config`)
and the Configure dialog template, `from: FR-011`. FR-011's `implemented` tag
and `[!done]` callout are then removed (a wiki edit, `main`).

**GOAL-004's spec-first ratio.** With markers, a product change can be
classified mechanically: regenerated (stamp and recipe updated together),
hand edit in a generated region (drift), or change in an unmarked file
(orphan change). Ratio = regenerated / all. That needs commit history, so it
is a git-only report, not in stage 0 and not on the dashboard.

Breaks: the large hand-grown parts (3 000 lines of `app.py`, 30 test files)
will stay orphan or adopted for a long time. Coverage starts at islands.

### 16. The AI claims "pass" wrongly

Two different claims, two different trust levels:

- **"Generated from the current spec"** — the fingerprint. Computed by a
  script from files anyone can read; recomputable by the human in the
  `terminal` plugin at any time. Trustworthy, unless someone hand-writes a
  stamp (which `check` cannot tell from a real one; the log and PR diff can).
- **"AC passes"** — written by the AI. Trust depends on the evidence kind,
  which the recipe fixes in the plan, before generation:
  `test` (re-runnable command, strongest), `dry run` (an excerpt in the PR,
  checkable by reading), `review` (LLM judgement, weakest, flagged as such in
  the PR table).

How a wrong pass gets noticed: the human re-runs the `test` checks before
merge; a later regeneration that fails the same test; Inspect; use. A
**clean regeneration** is a second, independent opinion on whether the recipe
is complete, but not on whether the output is correct.

Breaks: the dashboard's "generated" badge is the most visible thing in this
design, and it certifies provenance, not behaviour. A team that reads it as
"done and working" over-trusts it. The wording ("generated", never "done")
and the deferred/review markers in the recipe are the only guard.

---

## Not in stage 0

- Per-AC fingerprints (would ease scenarios 8 and 11).
- A read-only mount of product paths into the dashboard, so it can show hand
  edits, moves and orphans (scenarios 6, 7, 15).
- Enforcement: a pre-commit hook or CI job failing on `check`. Stage 0 is
  advisory, like the anchors.
- Capture printing "deliverables outdated by this capture" in its final
  report (cheap, first candidate for stage 1).
- The spec-first ratio report (git only).
- Sidecar stamps for formats without comments (JSON).
- Determinism controls (pinned model, temperature, cached generations) and
  any automatic regeneration on spec change.
- Generating tests from Given/When/Then ACs as their own recipes.
- Folding recipes into arc42 building-block pages (see Open questions).
- A dashboard section of its own for recipes (would amend ADR-0033).

---

## Bootstrap

The implement skill cannot generate itself before it exists.

1. **Capture this draft** (once chosen) into the wiki: the implement loop as
   an activity model and FRs (e.g. FR-029 "Implement requirements with the
   AI", FR-030 "Trace a deliverable to its requirements"), the glossary terms
   *recipe* and *generated region*.
2. **Build stage 0 by hand**, one PR: the ADR, `_templates/recipe.md`,
   `fingerprint.py` + `trace.py` + their contract test, the
   `/implement` skill and `_system/workflows/implement.md`, the `CLAUDE.md`
   type-table row and commit-policy row, the "Recipes" heading in the index,
   the dashboard's recipe load, FR badge and story-map badge. All of it
   orphan at first.
3. **Self-host.** Write RCP-001 for the implement skill (`from:` FR-029,
   FR-030, CON-001), and clean-regenerate the skill on a scratch branch. Diff
   against the hand-built one. Every gap in the diff is a gap in the
   requirement or the recipe; fix those, not the output. Keep whichever
   version the human prefers, stamp it. Same for `_templates/recipe.md`.
   `trace.py` itself stays hand-written code (adopt at most).
4. **Adopt FR-011** (scenario 15) and remove its ad hoc note.
5. **First real use: arc42.** `/implement FR-007` → recipes for the
   building-block template, the `CLAUDE.md` type-table region, the dashboard
   Building Block View region. Then FR-005 (links), with FR-006 rolling up.
6. **Then FR-008, the plan skill.** It would take over step 2 of this loop
   and keep the building block view current; at that point recipes may move
   into the arc42 building blocks (Open questions).

---

## Open questions

1. Does a recipe belong in `wiki/` at all? It is solution-side design, while
   `wiki/` is requirements knowledge. arc42 (FR-006) will bring solution-side
   types into the same vault; a recipe looks a lot like an arc42 building
   block's black-box description ("responsibility + the requirements it
   serves", FR-007). Keep recipes separate, or make them building blocks once
   arc42 exists?
2. The name: recipe, blueprint, generation spec?
3. IDs for recipes: `RCP-NNN` (fits the convention, adds to ISS-017) or
   named by target path (collides only on real conflicts, breaks the
   convention)?
4. Is adoption (stamping without generating) allowed, or must every marker be
   earned by a real generation?
5. Advisory or enforced: should a hand edit in a generated region block a
   commit? `CLAUDE.md` makes enforcement advisory elsewhere.
6. Which constraints are standing inputs (not listed per recipe), and who
   decides when a change to one triggers a regenerate-all?
7. Is the fp1 normative-text rule right per notation? EARS: the sentence;
   use case: main flow, extensions, guarantees; prose: prose plus ACs. Does
   anything normative hide in `> [!note]` callouts (e.g. "(human,
   2026-10-13)" decisions that sit in open points)?
8. A recipe has no raw source; its provenance is the plan approval in the log.
   Is `sources: []` acceptable for a page that is design, not captured
   knowledge?
9. Is approval-by-commit-plus-log enough, or does CON-001 want an explicit
   record per plan?

---

## Self-assessment

**Schema cost.**

| Item | Count | What |
|---|---|---|
| New content types | 1 | Recipe (`wiki/recipes/`, `RCP-NNN`) — the fourteenth type |
| New template fields | 3 | `target`, `from`, `fingerprints` (all on the new recipe template; no field added to any existing template) |
| New ADRs | 1 | Recipe type + marker syntax + fingerprint rules fp1 + "generated regions are not hand-edited" |
| Other | — | `CLAUDE.md` (type row, commit-policy row, log op `implement`), index heading, 2 glossary terms (content), one script + one shared module + one contract test, one skill + one workflow, dashboard: recipe load + 2 badges |

**Scenarios.**

| # | Scenario | Handling | Verdict |
|---|---|---|---|
| 1 | AC added | Fingerprint changes → outdated automatically → anchored regeneration | good |
| 2 | UC split | Outdated; add new UC to `from:`; regeneration diff is the equivalence check | good, noisy |
| 3 | Requirement dropped | Withdrawn source detected; regenerate without it or delete regions, recipe deprecated | good (glue untraced) |
| 4 | Refactor / split component | Moves detected by `check`; a real refactor is a recipe change + regeneration | partial |
| 5 | No git | State, drift, orphans all file-based; lose PR, revert, history, ratio | good |
| 6 | Code changed outside loop | Edits inside regions detected exactly; edits elsewhere that break behaviour not detected | partial |
| 7 | Merged change reverted | Stamp and code in one PR → revert restores both; code-only revert → stale stamp | good |
| 8 | Partial delivery | No per-AC granularity; split story, or `deferred` in recipe → "partial"; features roll up | partial |
| 9 | Spec edited mid-flight | Detected by construction on merge; regenerate before or after | good (not enforced) |
| 10 | Parallel changes | Region conflicts resolved by regenerating from merged spec; RCP IDs add to ISS-017 | partial |
| 11 | Cross-cutting | Works, but whole-requirement granularity → churn and coarse attribution; standing inputs | partial |
| 12 | Requirements merged | As 2; merged recipe needs a human design choice | good, noisy |
| 13 | Re-parent / renumber | Parent not fingerprinted; IDs masked; `restamp` via aliases | good (needs FR-021 aliases) |
| 14 | Export | Markers travel, classified "upstream"; harvest edits show as drift | good (template-marker leak to handle) |
| 15 | Orphans / spec-first ratio | Orphans = allow-list minus markers; generate / adopt / leave; ratio git-only | partial |
| 16 | Wrong "pass" | Fingerprint is script-computed and trustworthy; AC passes graded by evidence kind; "generated" ≠ "works" | partial |

**Works without git?** Yes for everything that drives the state (planned,
generated, outdated, hand-edited, moved, orphan, upstream). No for PR review,
revert, change history and the spec-first ratio.

**Effort to build stage 0.** About two days with the AI: `trace.py` +
`fingerprint.py` + contract test (~1 day, the marker parsing across comment
styles is the fiddly part), skill + workflow + template + ADR (~half a day),
dashboard badges + recipe load + test (~half a day). The ongoing cost is
larger than the build cost: every requirement edit means an LLM run and a
diff review per affected recipe.

**Fit with the wiki's conventions.** Good on most points: the link lives
once, on the more specific side, and requirement state is a projection
(ADR-0018); `status` is untouched; requirements and existing templates get no
new fields; drift is flagged, not repaired (advisory); the allow-list from
ADR-0031 defines the product; works without `.git` on the dashboard. Weaker
on: a solution-side type in `wiki/`; recipes without raw sources; one more ID
sequence for ISS-017; fingerprints stored twice (recipe and marker) on
purpose, reconciled by `check`.

**Biggest weakness.** The fingerprint is exact about the **inputs** and says
nothing about the **output**. Generation is non-deterministic, so
"generated" certifies provenance, not behaviour, every regeneration produces
a diff a human has to review, and an equivalence check by diff cannot tell a
meaning change from a model mood. Together with the rule that generated
regions are not hand-edited, this makes the approach a good fit for small
prose deliverables (skills, workflows, templates) and a poor one for the
large, hand-grown, tested code that is most of the dashboard, which will stay
orphan or merely adopted for a long time.
