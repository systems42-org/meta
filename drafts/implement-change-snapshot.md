# Implement — stage 0

## Why

- **Drink our own champagne.** Systems42 is built with itself (ADR-0028). Our
  loops so far — capture, inspect, clarify — only work on the spec. Nothing
  turns the spec into product. Product changes are made by hand in a chat, and
  the link back to the requirement is ad hoc (e.g. the "Implemented" note on
  FR-011).
- This works against GOAL-004 (spec and code in sync) and GOAL-007 (lead time
  from an agreed requirement to a shipped feature).
- Next we need the arc42 schema (FR-006, FR-007), and we want to build it
  *with* Systems42. So we need an implement loop first, in its simplest form.

## The implement loop (stage 0)

Implement is triggered by a human who wants one or more items realised.

1. The human names the items: one story, or a feature together with its
   stories — or a quality requirement or a decision (see Refactoring).
2. The AI reads the items, their acceptance criteria and their related pages
   (constraints, quality requirements, glossary terms, decisions). It checks
   that the items are ready (see open questions). If they are not ready, it
   says why and stops. If something is unclear, it asks the human instead of
   guessing.
3. The AI writes the **plan** into a new **change** (see Traceability). The
   plan says:
   - which files will be created, changed or removed,
   - for each acceptance criterion, how it will be met and how it will be
     checked,
   - which decisions (ADRs) the change needs,
   - what is explicitly not part of this change.
4. **Stop.** The human reviews the plan, then edits or approves it. No file is
   changed before the plan is approved. This holds for every change,
   including re-baselines (see below).
5. The AI implements the plan. If it has to deviate from the plan, it stops and
   asks. If the vault uses git, every commit carries trailers that name the
   change and the items it implements.
6. The AI checks every acceptance criterion and records it in the change:
   the criterion **quoted word for word**, and the result — pass / fail /
   cannot be checked — with evidence.
7. The AI lists the deliverables in the change (files, PR), sets the change to
   `implemented` and refreshes the delivery state. The requirement's text is
   not edited.
8. The AI delivers according to the commit policy: one branch and one PR per
   change, plus a log entry.

## Deliverables are generic

A Claude skill, a workflow, a template, a script and dashboard code all go
through the same loop. There is no separate implement skill per kind of
deliverable. When the deliverable is a Claude skill, implement may use the
skill-creator skill to write and test it.

## Traceability

### The change

A **change** is a new content type: one record per run of the implement loop.
Before the work it holds the plan; after the work it holds the results. It is
not thrown away after approval — it is the lasting record of what was done and
why.

- Frontmatter: `implements` (links to the requirements, quality requirements
  or decisions it realises), `decisions` (ADRs it produced), `deliverables`
  (files and PR — may be empty, see Re-baseline), and a status
  `proposed → approved → implemented | abandoned`.
- Body: the plan (files, a check for each acceptance criterion, out of scope)
  and, after the work, the **snapshot**: every implemented element quoted word
  for word, with its result and evidence.
- Changes are project content, like requirements: they live in the vault
  (e.g. `wiki/changes/`) and are not part of the product export (ADR-0031).
- Changes are history, like commits. Their deliverables lists are true at the
  time they were written and are never rewritten when files move later.

### The snapshot

The snapshot is the record of *which version* of a requirement was built. It
quotes the elements that were implemented, per requirement notation:

| Notation | Elements in the snapshot |
|---|---|
| User story / prose requirement | acceptance criteria |
| Use case | main-flow steps and extensions |
| EARS requirement | the EARS sentence |

The snapshot costs nothing extra: the change already lists every acceptance
criterion with its check and result. Quoting them word for word makes the
change self-contained — anyone can read exactly what was built, without
digging through history. Snapshots also double as **regression checks**: each
one says what was built and how it was checked (see Refactoring).

### Three links, none of which needs git

| Link | Stored in |
|---|---|
| Item ← change | the change's `implements` field. The item's page stays untouched; backlinks and the dashboard show the link from the item's side. |
| Change ← deliverables | the change's `deliverables` list. If the vault uses git, commit trailers (e.g. `Change: CHG-003`, `Implements: FR-012`) add the commit-level link, searchable with `git log --grep`. |
| Which version of the requirement | the snapshot in the change. |

The whole approach works without git: Obsidian with plain sync, an exported
vault, or another storage behind the dashboard. Git is an optional extra — a
full-page diff for humans, and trailers on commits.

The changes answer *how a requirement came to be built*. *Where it is built
today* is answered by arc42, once it exists: requirement → building block
(FR-005) → code location.

### Delivery state

| State | Rule |
|---|---|
| not planned | no change links the requirement |
| planned | a change with status `proposed` or `approved` links it |
| implemented | the current elements of the requirement match the snapshot of its last implemented change |
| outdated | implemented, but at least one element is new, changed or removed compared with that snapshot — or the requirement is deprecated |
| removed | deprecated, and a change has removed (or deliberately kept) its implementation |

"Outdated" means *the implementation is outdated*: the spec has moved ahead
of what was built.

The truth is derived — from the change records and the requirement pages. To
make it visible, a script computes it and writes it into the requirement's
frontmatter as a **generated field**:

```yaml
delivery: outdated   # generated — not planned | planned | implemented | outdated | removed
```

- **In Obsidian** it shows in the Properties panel and can be searched
  (`[delivery:outdated]`), on the page where you look anyway.
- **On the dashboard** it is a badge on the requirement, a filter
  ("implemented but outdated"), and a link to the last change with the delta
  (the new, changed or removed elements).
- The field is a cache, like `_system/index.md`. It is refreshed when the
  dashboard starts, on every inspect run and on every implement run. Between
  an edit in Obsidian and the next refresh it can be stale.
- Comparing elements, not whole pages, means an edit elsewhere on the page
  (a typo in the description, a new link) does not make a requirement
  outdated, and writing the `delivery` field does not either.
- The field needs a template change and an ADR.

### When a requirement changes later

Example: a step is added to a use case, or an acceptance criterion to a story.

1. The human edits the requirement page as usual. The page is always the
   current truth.
2. On the next refresh the requirement becomes **outdated**. Inspect reports
   it — a natural first consistency guardrail (FR-017).
3. The next implement run compares the requirement with the snapshot of its
   last implemented change, so the plan covers **only the delta** (e.g. the
   new step). It creates a new change with a new snapshot.
4. The old change stays as history. The chain of changes is the requirement's
   implementation history.

This is OpenSpec's delta idea turned around. You don't write deltas and merge
them into the spec; you edit the spec and get the delta by comparing it with
what was built, which fits a wiki much better.

Status and delivery state are two separate axes — how mature a requirement is,
and whether it is built:

| Moment | `status` | `delivery` |
|---|---|---|
| Implemented | accepted | implemented |
| A step is added | review (a substantive edit to an accepted page sends it back to review, per the commit policy) | outdated |
| The human re-accepts the new version (PR) | accepted | outdated |
| A new change implements the delta | accepted | implemented |

While all content stays `draft` (team meeting, 2026-10-12), `status` does not
change at all — `delivery` is then the only signal that the implementation is
outdated.

### Re-baseline: splitting, merging, rewording

Splitting an implemented requirement into two is common and must be possible
— more so for use cases (to make the spec readable) than for stories, which
are planning units and are usually split before they are built.

Example: UC-005 is implemented and split into UC-005 and UC-012, with no
change in behaviour. Without special handling, UC-005 would show as outdated
(elements removed) and UC-012 as not planned — both wrong.

- A **re-baseline** is a change with no deliverables. It touches only the
  spec. It `implements` every requirement involved (here UC-005 and UC-012),
  records which elements moved where, and takes a fresh snapshot of each.
- It covers splits, merges and rewording. A typo fix inside an acceptance
  criterion is the smallest re-baseline.
- Whoever does the restructuring proposes the re-baseline: the AI when it
  splits during capture or clarify, otherwise inspect, which notices that
  "removed" elements appear word for word on another page. The human approves
  it — a wrong re-baseline would hide a real gap.
- The history stays connected: UC-012's first change is the re-baseline,
  which links back to the change that originally built its elements.

### Dropping a requirement

Example: FR-012 is implemented, and the human decides it is no longer needed.

1. The human sets FR-012 to `deprecated`. The page is never deleted: IDs are
   never reused, and the changes still link to it.
2. Deprecation counts as *all elements removed*, so FR-012 becomes
   **outdated** — no new rule needed.
3. The next change implements the delta, which here means removing the code.
   Before anything is deleted, the plan checks the deliverables lists of other
   implemented changes: if another requirement uses the same file, the plan
   says so.
4. Afterwards FR-012's delivery state is **removed**.
5. Keeping the code on purpose is allowed: a re-baseline with the note
   "deprecated, code kept on purpose" also ends in `removed`, without deleting
   anything.

### Refactoring and architecture changes

Assumes arc42 exists. Example: the Dashboard building block is split into
Dashboard UI and Dashboard Server.

- **Delivery states do not change.** No requirement changed, and delivery
  compares the spec with what was built, not with how it is structured. This
  is correct.
- **A refactoring needs something to implement.** A change can implement a
  requirement, a quality requirement (e.g. maintainability) or a decision. A
  component split is an architecture decision, so it gets an ADR and the
  change implements that ADR.
- **Old deliverables lists are not rewritten.** They are history. The current
  location of a requirement's implementation comes from arc42.
- **Requirements are re-linked.** The plan skill moves the links from the old
  building block to the new ones as part of the split change (FR-008, second
  acceptance criterion).
- **Regression checks.** A refactoring change re-runs the checks from the
  snapshots of every implemented requirement linked to the affected building
  blocks — a regression list at no extra writing cost.

### Existing implemented items

Items implemented before this loop existed (e.g. FR-011, implemented by
ADR-0033) are backfilled as a retro change, so all items follow the same
rule.

## Not in stage 0

- No separate *plan* skill: planning is step 3 of implement. It will become its
  own skill once it has its own job (arc42, see below).
- No reading or writing of arc42 pages — the schema does not exist yet. The
  refactoring scenario above therefore applies only once arc42 exists
  (bootstrap step 3).
- No placing code by building block (FR-008, first acceptance criterion).
- No parallel work on several stories, no subagents per task.
- No new test infrastructure beyond what the deliverable already has.
- No automatic refresh on every edit (e.g. a pre-commit hook).

## Bootstrap

Stage 0 cannot build itself. The order is:

1. Capture this source into requirements.
2. Build the stage-0 implement skill **by hand** from those requirements, and
   record that work as the first change.
3. Use implement to realise FR-006 / FR-007: the arc42 schema, and Systems42's
   own level-1 building blocks (skills, dashboard, templates, ...).
4. Capture the requirements for a *plan* skill that reads the building block
   view and proposes updates to it (FR-008, second acceptance criterion).
   Build it with implement.
5. Teach implement to use the building block view when it places code
   (FR-008, first acceptance criterion).

A change is a per-change artifact, not an arc42 page. The plan skill reads the
standing arc42 documentation and proposes changes to it; it does not keep the
architecture inside individual changes.

## Open questions

- **Readiness.** Which items may be implemented? The team meeting on
  2026-10-12 decided that everything starts as draft and status is ignored for
  now. Options: any status, with an explicit go from the human · `review` and
  up · `accepted` only.
- **Change IDs.** Changes are created on branches — exactly the ID collision
  of ISS-017. Name them by date and slug, or after the branch, rather than by
  a counter?
- **Matching elements.** Without IDs on acceptance criteria and steps, an
  edited element shows up as one removed and one new element, and a moved
  element is found only by its exact wording. Good enough for stage 0, or do
  elements need their own IDs?
- **Work done by hand.** Does work done without the implement loop — e.g. a
  small refactoring with no ADR — also need a change, or is that an accepted
  gap?
- **Product, not project.** The implement skill is part of the product, so it
  must contain nothing specific to Systems42 and must be on the export allow
  list.
- **Name of the loop.** "Implement" — or "build" / "deliver"? Is it the fourth
  loop next to capture, inspect and clarify? "Change", "snapshot",
  "re-baseline", "delivery state" and the loop name need glossary terms.
- **Uncheckable acceptance criteria.** If an acceptance criterion cannot be
  checked by the AI, can the change still be set to `implemented`?
