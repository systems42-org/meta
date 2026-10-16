# Implement loop — scorecard for the five drafts

Independent judge's comparison of the five drafts in `drafts/`, scored against
the 16 scenarios in `drafts/stress-scenarios.md`. I wrote none of the drafts.
Claims about the repository were checked against the files on branch
`explore-implement` on 2026-10-16.

Short names used throughout:

| | Draft | Core idea |
|---|---|---|
| **A** | `implement-change-snapshot.md` | Change record per run, word-for-word snapshot, `delivery:` cached in the requirement's frontmatter |
| **B** | `implement-blind.md` | Implementation record per run (`IMP-NNN`), word-for-word check table, state computed, never stored |
| **C** | `implement-tests-as-trace.md` | Block-ID anchors on criteria, `verifies:` markers with fingerprints in checks, a tracer that runs them |
| **D** | `implement-spec-as-source.md` | Recipes; deliverable regions regenerated from the spec and stamped with fingerprints |
| **E** | `implement-declared-in-deliverables.md` | Deliverables carry `realizes: ns/ID@fingerprint`; a scanner computes the trace |

---

## 1. Summary

Ranking for stage 0:

1. **B (blind)**: the most complete and convention-true spine. The record sits on the specific side, the state is computed, and the verbatim baseline works without git. Weak, like most, on code drift (6) and wrong passes (16).
2. **A (change-snapshot)**: B's model plus better scope (QRs and ADRs can be implemented; a re-baseline covers merges). But the cached `delivery:` field is a stored projection (against ADR-0018), the read-only dashboard cannot write it, and it churns requirement pages.
3. **C (tests-as-trace)**: the only design that observes behaviour (6, 16) and survives spec moves at zero cost (2, 12). But it covers only about a third of the criteria deterministically, has no file-level trace, and its Obsidian report lands in an excluded folder.
4. **E (declared)**: the cheapest to build, and the best on revert, IDs and orphans. But a declaration is a bare claim (6 and 16 fail), spec-only moves cost product PRs, it is practically invisible in Obsidian, and it needs an ADR-0028 amendment.
5. **D (spec-as-source)**: precise about inputs and silent about outputs. The ongoing LLM cost per spec edit is high, the "don't hand-edit" rule fights the 3,057-line hand-grown `app.py`, and its markers ship Systems42 references without noting ADR-0028.

**Recommendation in one line:** start from B, add A's scope and re-baseline, compare normalised fingerprints instead of verbatim text (from D/E), and record test evidence by path (C). Defer anchors, `verifies:` execution, orphan scanning and generation (§7).

---

## 2. Scenario grid

H = handled, P = partly, F = fails. † = derived by judge (the draft did not
play the scenario; I applied its own mechanisms). Cells without † re-rate the
draft's own play-through; where my rating differs from the draft's self-rating,
see the note below the table.

| # | Scenario | A change-snapshot | B blind | C tests-as-trace | D spec-as-source | E declared |
|---|---|---|---|---|---|---|
| 1 | AC/step added | **H**: the element compare marks it outdated; the plan covers only the delta | **H**: drifted "1 new"; the new run re-checks all rows | **H**: the new line is untraced and the badge drops to 2/3; a reword shows as stale | **H**: the fingerprint changes → outdated; anchored regeneration (an LLM run even for a typo) | **H**: all declarations stale; `diff` shows the delta (git only); untouched files get re-stamped |
| 2 | UC split, same behaviour | **H**: a re-baseline change (no deliverables), human-approved; wiki-only | **H**: a verify-only run proves equivalence; committed to `main`, no PR | **H**: anchors move with the lines and markers name anchors, so zero work | **P**: regenerate and diff; a non-deterministic diff cannot separate a meaning change from model noise | **P**: a pure spec edit forces a product-file PR; which file realises which half is judgement |
| 3 | Requirement dropped | **H**: deprecated → outdated → removal change → `removed`; other changes' file lists flag shared files | **H**: "to remove" → removal run guided by old deliverables; demotion and removal in one PR | **P**: deprecated-but-verified or orphan checks are flagged; code no check exercised stays invisible; ADRs outside the trace | **H**: withdrawn source → retire the recipe; glue outside regions is found by search | **H**: `deprecated-target` → removal run; function-level sharing is AI judgement |
| 4 | Refactor/split a component | **H**: delivery unchanged (correct); the change implements the ADR; snapshots give the regression list | **H**: regression run over the block's requirements; re-pointing is drift-neutral; stale-path check | **H**: "trace diff: none" proves a pure refactor; the split leaves block links to arc42 | **P**: moves are detected, but hand refactors inside regions fight regeneration; a cut region breaks markers | **P**: works inside the loop; a refactor outside it silently drops declarations |
| 5 | No git | **H**: trace and state are files only; trailers optional (no-git delivery not spelled out) | **H**: trace unchanged; explicit before-copies + chat diff for delivery | **H**: anchors, markers and tracer read files; the review trail moves to the log | **H**: all state is file-based; loses PR, revert, ratio | **P**: current state works; `diff`, `check --against` and lost-declaration checks are git-only, so the AI re-checks everything blind |
| 6 | Code changed outside the loop | **F**†: the snapshot compares spec vs snapshot, never code; stays "implemented" until a later run re-checks | **F**†: same; only a deleted file shows (Inspect stale-path) | **P**†: a broken behaviour turns its check *failing* on the next `make trace`, but only for test/rule criteria (≈⅓); no CI | **P**: hand edits inside regions caught exactly (`out` hash); breakage via code outside regions unseen | **F**: declaration stays green; only a `verifies:` test someone runs would notice |
| 7 | Merged change reverted | **H**†: the record (status `implemented`, snapshot) is in the reverted PR, so it disappears and state falls back to the older change or "not planned"; a code-only revert is invisible | **H**†: the PR revert returns the record to `approved` → "planned" (not falsely implemented); needs a `dropped` rule like the closed-PR one | **H**†: checks and markers leave with the code; criteria fall back to unchecked; a code-only revert → *failing* | **H**: stamp and code in one PR revert together; a code-only revert → stale stamp | **H**: declarations leave with their code; log needs an `implement-reverted` entry |
| 8 | Partial delivery | **P**†: the snapshot holds only what was built, so the rest shows "outdated" (not-yet-built and drifted look the same); no feature roll-up defined | **P**†: stage 0 forbids partial records; failing rows need human acceptance; the state table has no row for that; the feature roll-up exists | **H**†: native per criterion: `(planned)` markers survive a merge ("2 verified, 1 planned"); features roll up | **P**: whole-requirement fingerprint; `deferred` rows or split the story | **H**: `[ac1]` subsets, union over files; UC/EARS only free labels |
| 9 | Spec edited mid-flight | **P**†: the merge brings an old snapshot → outdated (correct), but the branch wrote `delivery: implemented` into the page, which is wrong on `main` until the next refresh | **H**†: check table vs current text → drifted right after merge; the plan isn't re-validated before merge | **H**†: reworded anchored line → stale marker; new line → untraced, both on the first scan after merge | **H**: detected by construction on merge; not enforced before | **H**: `check --against main` before the PR; stale on merge at worst |
| 10 | Parallel changes, ISS-017 | **P**†: new `CHG` sequence collides; both branches rewrite the cached `delivery:` line in the same requirement pages → frontmatter conflicts; "last implemented change" order undefined | **P**†: `IMP` sequence; plan commit to `main` reserves IDs only against branches cut after it (the 2026-10-13 collision was two sessions from the same `main`) | **H**†: no new IDs; anchor commit to `main` first; duplicate anchors reported; marker conflicts are real git conflicts | **P**: `RCP` sequence adds to ISS-017; region conflicts resolved by regenerating | **H**: no new IDs; fingerprint disambiguates colliding requirement IDs |
| 11 | Cross-cutting QR/CON; one file, many reqs | **H**†: a change may implement a QR or an ADR; trace is per requirement, so no per-file churn; QR snapshot elements not defined in the notation table | **P**†: `realizes:` and check items cover FR/UC only; QRs and constraints have no place except `related:` | **P**†: QR scenario anchors are "not in stage 0"; many markers per check are fine; no file-level view | **P**: one QR edit → N regenerations; "standing inputs" for global constraints | **P**: "declare where enforced"; file granularity |
| 12 | Two requirements merged | **H**†: a re-baseline covers merges explicitly; elements found by exact wording elsewhere | **P**†: a verify-only run fixes the merged FR, but the deprecated one stays "to remove" forever; there is no row result for "moved" | **H**†: cut and paste moves anchors; duplicates reported and re-pointed | **P**: regenerate and diff (same noise as 2); the human picks between two recipes' designs | **P**: `retarget` does the mechanics, but a spec-only merge again costs a product PR |
| 13 | Re-parent / renumber | **H**†: elements unchanged by re-parenting; an FR-021 move script rewrites `implements:` links vault-wide (snapshot quotes too) | **H**†: as A; `realizes:` keeps working on filenames if IDs go | **H**†: anchors are independent of IDs and pages; ID-like link aliases inside a criterion can false-stale | **H**: parent not fingerprinted, IDs masked; `restamp` via `aliases:` (not yet in FR/UC templates) | **H**: aliases + `#ref` masking + `retarget`; a renumber becomes a product PR |
| 14 | Export to a new project | **H**†: changes live in `wiki/`, never exported; deliverables carry nothing; harvested method work arrives without a change | **H**†: same as A | **P**†: markers in shipped tests/evals name Systems42 anchors (ADR-0028); unnamespaced slugs can collide with a project's own anchors | **H**: `system=` tag → "upstream"; template-marker leak handled by ignoring `wiki/`; ADR-0028 not addressed (§5) | **H**: namespace → `foreign`; needs an ADR-0028 amendment |
| 15 | Orphan code; spec-first ratio | **P**†: no orphan view (could be allow-list minus union of `deliverables`, which go stale); ratio from `Change:` trailers, git only | **P**†: orphans only by the same stale union; ratio "PRs with a record / all product PRs", git/GitHub only | **F**†: "why does this file exist" has no answer for code no check exercises; no orphan list; ratio only via `Verifies:` trailers | **H**: orphans = allow-list minus markers, well defined; adopt/generate/leave; ratio deferred | **H**: orphan list from the scanner, `none` entries; ratio deferred and optimistic |
| 16 | AI claims "pass" wrongly | **P**†: per-AC result and evidence in the record, reviewed in the PR; nothing re-verifies later except a refactor's regression run | **P**†: per-row evidence; "fail, accepted by human" explicit; every later run re-walks all rows, a repeated second look | **P**†: strongest: test/rule evidence is re-executable by anyone; judged lines need the human's merge; still, a marker can claim more than its test proves (C found this for FR-011) | **P**: the stamp is script-computed and trustworthy, but it certifies provenance, not behaviour; AC evidence graded by kind | **F**: the trace carries no result at all; evidence sits in the log/PR; the draft itself calls false claims "durable and green" |

**Where I differ from a draft's self-rating:** D 2 and 12 (theirs: good, noisy → P: the diff cannot prove equivalence); D 15 (partial → H, as for E: the orphan set is mechanically defined; both defer the ratio); E 2, 4, 5, 11, 12 ("works / mostly" → P for the costs and losses the draft itself names); E 16 ("weak" → F).

**Tally (H/P/F):** A 10/5/1 · B 9/6/1 · C 10/5/1 · D 8/8/0 · E 9/5/2. The grid alone doesn't decide the ranking. A's grid lead rests on its *scope* (11, 12), and C's on behaviour; §3 and §4 carry the rest.

---

## 3. Other criteria

| Criterion | A change-snapshot | B blind | C tests-as-trace | D spec-as-source | E declared |
|---|---|---|---|---|---|
| Stage-0 build effort | Medium, ~2–3 d (no estimate given): type, template, element parser per notation, refresh script writing frontmatter, dashboard badge/filter | Medium, 2–3 d (own estimate, plausible): ADR, template, workflow, skill, Inspect checks, dashboard panel as first run | Medium–high, 2–3 d plus ongoing: tracer ~300 lines, evals, a new mount, retrofitting markers; writing checks is the recurring cost | Medium to build (~2 d), **highest ongoing**: an LLM regeneration and a human diff review per affected recipe on every spec edit | **Lowest**, 1–1.5 d (own estimate, plausible): scanner, skill, workflow, panel + `/trace` page |
| New content types / fields / ADRs | 1 type (change); 3 fields on it + **1 generated field on existing requirement templates** (`delivery`); ADRs: type + field, **plus an ADR-0018 amendment** it doesn't count | 1 type (`IMP`); 2 fields (`realizes`, `deliverables`), `status` reused like Issues; 1 ADR | 0 types; 0 frontmatter fields; 1 config key (`checks:`), block-ID body convention, marker grammar, `judged.md`; 1 ADR | 1 type (recipe); 3 fields (`target`, `from`, `fingerprints`); 1 ADR (+ an ADR-0028 amendment it doesn't count) | 0 types; 0 template fields; 1 optional config key, 4 log ops, sidecar; 1 ADR + ADR-0028 amendment |
| Visibility in Obsidian (no Dataview) | **Best**: `delivery:` in the Properties panel of the requirement page, searchable `[delivery:outdated]`; changes are pages with backlinks | Records are pages; backlinks + graph show *that* work was done, not *whether it is current* | Block links with hover preview; `_system/trace.md` is in an **excluded folder** (`.obsidian/app.json`), so it doesn't show in search or graph (likely still in Backlinks) | Recipes are pages with backlinks; freshness only via the terminal plugin | **Weakest**: no backlinks (plain IDs); `_system/trace.md`, `docs/`, `_system/workflows/` and dot-folders all excluded or hidden; terminal plugin only |
| Visibility on the dashboard | Badge, filter, link to delta; no new mount (reads `wiki/`) | Panel + badges; no new mount (records are in `wiki/`) | Panel, badges, delivery list; **new mount** for `trace.json`; empty-file workaround | Badges from `wiki/` alone; cannot see hand edits/reverts (deliverables not mounted) | Richest panel and `/trace` page, but needs a **read-only mount of the whole repo root** into a LAN-served container |
| Works without git | Yes (trace); no-git delivery not described | **Yes**, delivery explicitly designed | Yes | Yes (state); loses revert/ratio | Mostly; `diff`/`--against` lost |
| Fit with conventions | Mixed: edge on the specific side is fine; a stored projection on requirement pages contradicts ADR-0018's decision; new ID sequence; plain-path deliverables | **Good**: ADR-0018 conv. 1, state projected; Issue-style lifecycle; plain paths (acknowledged); new ID sequence | Good: no fields; but "check" collides with inspect vocabulary (ISS-009), Systems42 markers in shipped files (ADR-0028), anchors are a capture discipline | Weakest: a solution-side type in `wiki/` without sources, a heavy new "never hand-edit" rule, Systems42 markers in shipped files | Good on the wiki side (no type, no ID, ADR-0018); poor on the product side (ADR-0028, no wikilinks, sidecar exceptions) |
| Reliance on discipline vs mechanism | Medium-high: the AI writes verbatim snapshots; refresh is manual; hand work outside the loop leaves no change | Medium: the AI writes rows, the compare is mechanical; work outside the loop invisible | **Lowest for behaviour**: results come from execution; but anchors must be preserved, markers must be honest, and `make trace` must be run | High: "don't hand-edit regions" is a rule; stamps are scripted (good); output correctness unverified | **Highest**: declarations must travel with code, land in the same commit, be honest; the revert entry is manual |

---

## 4. Scenarios that separate the designs

Scenarios 1, 3, 5, 7, 9 and 13 barely separate them: every design detects
spec changes (1, 9), finds removal candidates (3), keeps its trace in files
(5), reverts with the PR (7), and survives renames with an alias or a link
rewrite (13). The real differences:

- **6 and 16: is anything watching behaviour?** Only C turns a broken
  behaviour into a *failing* state, and only for the ≈⅓ of criteria that get a
  deterministic check (C's own count of 68 criteria, which I reproduced). D
  catches hand edits inside generated regions, nothing else. A, B and E certify
  a past claim. This is the single biggest conceptual split. No draft has CI,
  and the repository has none (`.github/` does not exist), so even C's
  advantage depends on someone running `make trace`.
- **2 and 12: who pays for a pure spec reorganisation?** C pays nothing
  (anchors move with the lines). A and B pay a wiki-only re-baseline or
  verify-only record, with no PR. E pays a product-file PR. D pays an LLM
  regeneration whose diff cannot prove equivalence. Use-case splits are
  expected to be common (FR-024 brings Cockburn use cases), so this matters
  more than it looks today, when `wiki/use-cases/` is still empty.
- **14: does Systems42's trace ship in the Starter Kit?** A and B keep the
  trace in `wiki/` and ship nothing. C, D and E put Systems42 references into
  exported product files and need an ADR-0028 decision. E and D at least
  namespace them; C does not.
- **15: orphan deliverables.** Only D and E can list product files with no
  requirement behind them, mechanically (ADR-0031's allow-list minus traced
  files). A and B could approximate it from `deliverables:` lists that go
  stale after moves. C cannot answer it at all.
- **8: per-criterion granularity.** C (anchors) and E (`[ac1]`) represent
  "some criteria built" natively. A, B and D only show it as drift or
  `deferred`.
- **10: new ID sequences.** C and E create none. A, B and D each add one more
  sequence to ISS-017. A also turns every parallel run into frontmatter
  conflicts on the requirement pages it caches into.
- **Obsidian visibility** (not a scenario, but a stated criterion): only A
  shows the state on the requirement page itself. In this vault, a generated
  Markdown report in `_system/` (C, E) is hidden from search and graph by
  the vault's own exclusion list.

---

## 5. Corrected claims

**All drafts**
- "FR-011 is the only ad-hoc trace." FR-010's Hierarchy section also says
  "FR-011 (implemented)" (`wiki/functional-requirements/FR-010-…md:43`). A
  backfill that cleans FR-011 must clean FR-010 too.
- The "team decided everything stays draft" premise is real: CON-003 records
  "All new content starts as `draft`; the status is otherwise ignored for now."

**A (change-snapshot)**
- "Refreshed when the dashboard starts": the dashboard mounts `wiki/` **read-only**
  (`_system/apps/dashboard/compose.yaml`; the only read-write mount is
  `dashboard.yaml`). The container cannot write `delivery:`. It would have to
  be a host-side step in `dashboard.sh`, which then dirties requirement pages
  on every start.
- "The field is a cache, like `_system/index.md`… needs a template change and
  an ADR": understated. ADR-0018's decision is "cross-cutting views are
  projections… never stored artifacts", and its convention 4 allows generated
  output only in `_system/apps/dashboard/` or as LLM audit output. A
  derived state written into content pages needs ADR-0018 amended, not just a
  field ADR. `index.md` is a catalog of pages, not a value projected back
  onto them.
- Deliverables are plain repository paths, not wikilinks. B acknowledges the
  same bend of "every cross-reference is a real link"; A does not.

**B (blind)**
- "Commits the record alone to `main`… reserves the ID": only against
  branches cut *after* that commit. Both ISS-017 incidents were sessions
  started from the same `main`, so the plan commit narrows the race; it does
  not close it.
- "ID collisions do not arise [without git], because there is a single
  writer": not with Obsidian Sync or a shared drive, which C rightly notes
  produce conflict copies.
- Correct and verified: the dashboard does not mount `.git`; `new-project.sh`
  creates every `wiki/*/` folder it finds (lines 203–204), so
  `wiki/implementations/` would propagate. Unstated: a new `wiki/` type also
  needs `app.py`'s hard-coded maps (`_TYPE_FOLDER`, the label map) and the
  tests' `WIKI_FOLDERS` list updated (A and D share this cost).

**C (tests-as-trace)**
- "Search works too: `path:_system/trace "failing"`" and "the graph view
  gets a hub node `trace`; filter it out with `-path:_system`": `_system/` is
  already in `.obsidian/app.json` → `userIgnoreFilters`, and
  `docs/GETTING-STARTED.md` says those folders are hidden from graph, search,
  quick switcher and link autocomplete. The file is not searchable and not in
  the graph to begin with. The Backlinks claim probably holds (Obsidian
  documents exclusion for search, graph and unlinked mentions), but I did not
  test it.
- Check root `_system/scripts` of kind `test`: the only test there today is
  `test-new-project.sh` (bash, no functions to mark). There are no
  `_system/scripts/test-*.py` files.
- Verified and accurate: the dashboard tests set environment variables and
  import `app` at module level and run without pytest; the 68-criteria count;
  the FR-011 finding (`test_hidden_section_and_area_leave_nav_and_footer`
  checks nav and footer only, not "route and search hits remain"); the mount
  list.

**D (spec-as-source)**
- "`fingerprint.py` in `_system/apps/dashboard/`, so the dashboard image
  (built from that directory) and `trace.py` share one copy": the Dockerfile
  copies files by name (`app.py`, `catalog.py`, `help.md`, `templates`,
  `static`). It needs a new `COPY` line, or the module is silently missing in
  the container.
- "A dry run of a skill on a file in `raw/examples/`": `raw/examples/` holds
  only `.gitkeep`. There are no fixtures yet.
- **Missed convention:** markers like `s42:generated system=Systems42
  recipe=RCP-003 from=FR-029,…` are Systems42-specific content in exported
  product files. That is the same ADR-0028 tension C and E flag. D presents
  it as "ADR-0031 §5 in machine-readable form" and does not mention 0028.
- The running example uses QR-003 as "skills state their gates up front"; the
  real QR-003 is *sub-index navigability*. The IDs are labelled hypothetical,
  but reusing a live ID invites confusion.
- Template-marker leak (scenario 14): the risk is smaller than stated. No page
  in `wiki/` contains an HTML comment today, although `_templates/` has
  several, so capture already drops template comments.

**E (declared)**
- "Search for `systems42/FR-011@` finds declarations in `docs/`,
  `_system/workflows/`, anchors" and "the graph view connects" `_system/trace.md`:
  all of `_system/`, `docs/` and `CLAUDE.md` are excluded in this vault's
  Obsidian config (above). In Obsidian, the declarations are reachable only
  through the terminal plugin, which is installed (`.obsidian/community-plugins.json`).
- The comment-leak argument for keeping `_templates/` declarations in the
  sidecar is weaker than stated, for the same reason as in D.
- The `/repo:ro` mount: correct that `.git` need not be read, but it also
  exposes `raw/` (meeting sources) and everything else to a container that
  serves the LAN (`DASH_PUBLIC_URL`, `/join`). That needs saying in the ADR.
- Accurate, not overstated: the ADR-0028 conflict is real (its consequences
  say product files "must stay free of Systems42-specific content"), and the
  analogy to ADR-0031's amendment (cited ADR numbers point into this
  repository) holds. There is indeed no CI. About 200 tracked files sit outside
  `wiki/` and `raw/` (220). `app.py` has 3,057 lines.

---

## 6. Transferable ideas

| Idea | From | Fixes | In |
|---|---|---|---|
| **Normalised fingerprint** (drop frontmatter, `## Hierarchy`/`## History`, callouts, `> follows` lines; links → display text; ID tokens masked), computed by a script, never by the LLM | D, E | Verbatim matching makes every typo or renumber "drift" (B's own biggest weakness; A's "matching elements" question) | A, B: keep the verbatim copy (it is the no-git diff that D and E lack), but compare by normalised hash per element |
| **Block-ID anchors on criteria/steps** (`^ac-…`, unique, ID-independent) | C | "Changed vs removed+new" ambiguity; moves in splits and merges (2, 12) handled by exact wording only; E's ordinal `[ac1]` labels that shift and don't exist for use cases | A, B, E (stage 1) |
| **Evidence kinds** (test / rule / eval / judged; or test / dry run / review) as a column, with re-runnable paths | C, D | A/B/E evidence is free text, with no trust grading for scenario 16 | A, B (stage 0: a column; stage 1: C's `verifies:` markers make test rows re-runnable) |
| **Tracer runs the marked tests** and turns a broken behaviour into *failing* | C | Scenario 6 fails in A, B, E | A, B (stage 1, for the dashboard/script share of criteria) |
| **Orphan list = ADR-0031 allow-list minus traced files**, with explicit `none` entries | D, E | A, B, C cannot answer scenario 15 | A, B: union of `deliverables` of the latest records per requirement (stage 1) |
| **Re-baseline** as a named change kind, covering split, merge and reword; Inspect proposes it when "removed" text reappears verbatim elsewhere | A | B's merge gap: a deprecated-by-merge requirement stays "to remove" (12) | B: add a row result `moved → [[target]]` |
| **Changes can implement a QR or an ADR** (a refactor implements its decision) | A | B and C have no place for cross-cutting QR/CON or refactors (11, 4) | B, C |
| **Standing inputs**: global constraints (English only, ADR-0028) are named once in the workflow, not per record | D | Mass churn when a global constraint is edited (11) | all |
| **Plan record committed to `main` at approval** | B | A doesn't say when a change becomes visible; C's open question 8 (an approved plan leaves no trace) | A, C |
| **Before-copies plus chat diff** as no-git delivery | B | A has no no-git delivery procedure; C and E fall back to the log only | A, C, E |
| **`adopted` vs earned**: mark back-filled traces as such | D | B's and A's retro records for FR-011 look identical to verified loop runs | A, B |
| **Namespace on references** (`systems42/…`) | E | C's unnamespaced anchors in shipped tests can collide in a spawned project | C, D |
| **`retarget` / `restamp` as a deterministic script** called by the FR-021 move script | D, E | Mass renames by hand or by LLM | C (markers), and any design whose script reads IDs |
| **"No record" / "unchecked", never "not implemented"** | B, C | A's "not planned" mislabels the many things already built by hand | A |

---

## 7. Recommendation

**Stage 0 = B's spine, with four grafts.** This is the smallest design that
covers scenarios 1–5 fully, stays inside ADR-0018 and ADR-0028, needs no new
dashboard mount, and leaves the plan skill (FR-008) what it needs: where
earlier work went, per requirement.

In stage 0:
1. **B's implementation record**, one per run in `wiki/implementations/`:
   `realizes:`, `deliverables:`, an Issue-style lifecycle in `status`, plan +
   check table + delivery. The plan record is committed to `main` at approval,
   and deliverables plus the `done` record go by PR. B's no-git delivery stays
   as written. One ADR; the `CLAUDE.md` type table and commit-policy rows
   by PR.
2. **A's scope:** `realizes:` accepts QRs and decision records as well as
   FR/UC, so a refactor implements its ADR (4, 11). A **re-baseline** is a
   verify-only record whose rows may say `moved → [[X]]`, closing B's merge
   gap (12).
3. **A deterministic compare script** (from D/E): it stores the verbatim text
   per check row and compares a normalised per-row fingerprint. The state is
   computed by the script for Inspect and by the dashboard from `wiki/` alone.
   Nothing is written back into requirement pages: **drop A's `delivery:`
   field**.
4. **An evidence-kind column** (test path / command / dry run / judged by
   human / review), so a reviewer can grade a "pass" (16). Records back-filled
   by hand (FR-011, the stage-0 build itself) are marked `retro`.

Waits for stage 1, in this order:
- **C's block-ID anchors**: once the first use-case split or a wave of
  rewording drift appears, or when FR-024 brings Cockburn use cases.
- **C's `verifies:` markers + a tracer that runs tests**, for the dashboard
  and script deliverables, with CI if the team sets it up (scenario 6).
- **An orphan report** from the allow-list minus current deliverables (15).
- **The spec-first ratio** from PR history (git-only).

Not recommended: **D's regeneration** as a general mechanism. It might be
worth one experiment later on a single small prose deliverable (a workflow
file). **E's in-file declarations** would need an ADR-0028 amendment for
little gain once records exist. **A's cached field** is out unless ADR-0018
is deliberately amended; an Obsidian Bases view would be the cleaner route
to on-page visibility.

Decisions the human must make before capture: readiness gate (any status +
explicit go, given CON-003); record IDs (`IMP-NNN` vs date-slug, ISS-017);
whether verbatim or normalised matching is the rule; whether to commit the
plan to `main`.

---

## 8. Scenarios still missing

- **17. Notation change without behaviour change.** A story is rewritten as
  EARS sentences or a Cockburn use case (FR-024–FR-026). It is like scenario 2,
  but every element changes form, so verbatim, fingerprint and anchor matching
  all break at once.
- **18. Trace-schema migration.** The fingerprint rule, the check-item parser
  or the FR template's "Acceptance criteria" heading changes. Does every
  requirement go drifted/stale at once, and how is the mass re-baseline
  approved?
- **19. Deliberate code-first change.** An intended hotfix changes behaviour,
  and the spec is captured afterwards. Scenario 6 covers *unintended* drift;
  this one is the spec-first ratio's negative case, and the design must record
  it honestly rather than as a normal run.
- **20. Harvest back.** Method work done *with implement* in a spawned project
  returns through `new-project.sh harvest` (ADR-0031 amendment). Scenario 14
  only asks what ships out; what happens to the project's records and markers
  on the way back?
- **21. One-off criteria.** A criterion is true once ("when this feature
  ships, existing ADRs have been reviewed", FR-009). How does the state treat
  it after release? C raises this; no scenario forces the others to answer.
- **22. Abandoned or crashed run.** The run stops after some deliverables are
  written but before check and record. What is left on the branch or in the
  working tree (especially without git), and what does the state show?
- **23. Different model or harness re-runs a check or a regeneration.** This
  bears on QR-001/QR-002 and ISS-007: is a "pass" or a regenerated region
  reproducible across models, and does the record say which model produced it?
- **24. Non-file deliverables.** A deliverable is a setting, a release tag or
  a published Starter Kit version rather than a file in the repository.

---

**Ranking**
1. B (blind): convention-true spine, computed state, verbatim baseline works without git.
2. A (change-snapshot): best scope and re-baseline idea; its cached `delivery:` field breaks ADR-0018 and cannot be written by the read-only dashboard.
3. C (tests-as-trace): the only one that observes behaviour and survives spec moves for free, but covers ≈⅓ of criteria and has no file-level trace.
4. E (declared): cheapest, best on revert, IDs and orphans; claims stay green through drift and wrong passes, invisible in Obsidian.
5. D (spec-as-source): exact about inputs, silent about outputs; high ongoing LLM cost and a "don't hand-edit" rule the hand-grown dashboard cannot follow.
