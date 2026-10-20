# Implement — the fourth loop (v1)

*A deliberately small first version. It assumes git and lets git do the
bookkeeping. The full design — change records, snapshots, fingerprints,
guardrails, 24 scenarios — stays in `drafts/implement-merged.md` as the later
expansion stage, to be built only when v1 shows that we need it.*

---

## Why

- **Drink our own champagne.** Systems42 is built with itself (DR-028). Our
  loops — capture, inspect, clarify — all end in the spec. Nothing turns a
  requirement into a deliverable (a Claude skill, a workflow, a template, a
  script, dashboard code), and nothing records which requirements are built.
- The need already shows: FR-011 carries an ad-hoc `implemented` tag and an
  "Implemented" note, and FR-010 says "FR-011 (implemented)". Nothing keeps
  either true.
- Next we need the arc42 schema (FR-006, FR-007). We want to build it *with*
  Systems42, so the implement loop comes first, in its simplest form.

## The idea in one paragraph

A requirement carries one field, `delivery`, that says whether it is built.
The implementing PR sets it, together with the code, and its commits name the
requirement in a trailer. Git then answers everything else: *when* it was
built (the commit that set the field), *what* was changed for it
(`git log --grep`), and *whether the requirement changed since*
(`git diff` against that commit). The PR description holds the plan and the
results of the acceptance check. There is no new content type.

## The loop

Implement is triggered by a human who wants one or more requirements built.

1. **Pick.** The human names the requirements — by default **one story or one
   use-case slice per run** (a part of a use case, e.g. the main flow plus one
   extension), so that the plan stays readable.
2. **Ready?** The requirement has acceptance criteria (or steps), and no open
   Issue affects it. If not, the agent says why and sends it to clarify. It
   never implements around an open question.
3. **Plan.** The agent proposes the plan in chat: a short summary first
   (which criteria, which files), then for each acceptance criterion how it
   will be met and how it will be checked, and what is out of scope.
4. **Approve.** The human says go, or edits the plan. Nothing is built before.
5. **Build.** On a branch `implement/<id>-<slug>`. Every commit carries the
   trailer `Implements: FR-012`. If the plan has to change in substance
   (other files, other criteria), the agent stops and asks.
6. **Check.** The agent walks every acceptance criterion and notes for each:
   pass or fail, and the evidence (a test, a command, a review).
7. **Mark.** In the same PR the agent sets `delivery: implemented` on the
   requirement page — or `partial`, if only a slice of a use case was built —
   and appends a log entry
   `## [YYYY-MM-DD] implement | FR-012 <title>`.
8. **Deliver.** One PR. Its description holds the approved plan and the check
   results. The human merges; branch protection on `main` requires a human
   review, so the agent cannot merge its own PR.

## Traceability

### The field

```yaml
delivery: implemented   # (absent) | partial | implemented | outdated | removed
```

- **(absent)** — no record. Honest wording: not "not implemented", because
  much was built before the loop existed.
- **partial** — some slices of a use case are built, not all. Which ones is
  not written on the page (that would itself change the page); the trailers
  say it: `Implements: UC-005 (slice: main flow)`. "Partial" describes the
  state of the requirement, not an activity, so it stays true when nobody is
  working on it.
- **implemented** — set by the implementing PR.
- **outdated** — set by the drift check (below): the requirement changed
  after it was implemented.
- **removed** — the requirement is deprecated and its implementation was
  removed (or deliberately kept, with a note).

`delivery` is separate from `status`: status says how mature a requirement
is, delivery says whether it is built. An `accepted` requirement can be
unbuilt; a `draft` one can be built (everything is draft for now, CON-003).

### What git answers

| Question | Answer |
|---|---|
| When was FR-012 built? | the last commit that set `delivery: implemented` on its page |
| What was changed because of FR-012? | `git log --grep "Implements: FR-012"` — commits, files, diffs |
| Why does this file exist? | `git log` on the file, and the trailers of its commits |
| Has FR-012 changed since it was built? | `git diff <that commit> -- <page>`, ignoring the `delivery` line |
| What exactly changed? | the same diff — the delta for the next run |
| How was it planned and checked? | the PR description, found via the commit |

### The drift check

A small script, `_system/scripts/delivery.py`, run by inspect: for every page
with `delivery: implemented` or `partial`, it diffs the page against the
commit that last set the field, ignoring the `delivery` line itself. If anything else changed, it
sets `delivery: outdated` and reports the diff. Later a GitHub Action can run
it on every merge; v1 does not need that.

The check works per page, so a typo fix also makes a page outdated. The agent
then looks at the diff and, if there is no functional change, sets
`implemented` again in a commit with the trailer
`Implements: FR-012 (no functional change)`. The human sees it in the diff.

### Visibility

- **In the harness:** the agent reads the field and runs the script.
  Capture and clarify say so when they edit a page with
  `delivery: implemented` ("this makes FR-012 outdated") — that needs only the
  field, no script.
- **In Obsidian:** the field in the Properties panel, searchable with
  `[delivery:implemented]` or `[delivery:outdated]`.
- **On the dashboard:** a badge per requirement and a filter, read from the
  field. Small, and a good first real run of the loop.

## Typical cases

- **A criterion is added** to an implemented story: the drift check sets it
  outdated; the diff is exactly the new criterion; the next run builds it and
  sets `implemented` again.
- **A use case is built slice by slice:** the first run sets `partial`, each
  further run names its slice in the trailer, the last one sets
  `implemented`. `git log --grep "Implements: UC-005"` lists the slices built
  so far.
- **A requirement is split** with no change in behaviour: in the split commit
  the agent sets `delivery: implemented` on both pages and says "no
  functional change"; the human sees it in the diff.
- **Two requirements are merged:** the remaining one keeps `implemented` if
  everything was built; the other one is deprecated with `delivery: removed`
  and a note "merged into …".
- **A requirement is dropped:** deprecated + `implemented` means code is
  waiting to be removed; inspect lists it. A removal PR (trailer
  `Implements: FR-013 (removal)`) removes the code and sets `removed`. The
  deprecation and the removal go in one PR.
- **A refactoring** changes no requirement, so no field changes. Its commits
  name the decision they implement (`Implements: DR-0NN`).
- **A merged PR is reverted:** the revert also reverts the field.
- **A run crashes:** nothing reached `main`; the branch can be resumed or
  deleted.
- **Two parallel PRs** set the field on the same page: a trivial merge
  conflict.

## Kept from the full design, because they are cheap

- The plan is approved before anything is built.
- One story or use-case slice per run, and a plan that opens with a summary.
- Branch protection: the agent cannot merge its own PR.
- Capture and clarify warn when they edit an implemented requirement.

## Not in v1

All of this is designed in `drafts/implement-merged.md` and waits until v1
shows the need:

- working without git;
- a change record per run in the vault (plan and evidence visible in
  Obsidian and the dashboard, not only in GitHub);
- tracking per acceptance criterion (snapshots, fingerprints) instead of per
  page — v1 knows that a use case is `partial`, but not which criteria are
  built, except from the trailers;
- detecting code changed outside the loop, running tests on merge, an
  independent verifier;
- a GitHub Action that keeps the field current on every merge.

## Bootstrap

1. **Capture this source** (grill-gated). Expected: a feature "Implement
   requirements" with a few stories (loop, delivery field, drift check,
   warnings in capture and clarify); glossary terms *implement*, *delivery*
   and *use-case slice* (Jacobson's sense, Use-Case 2.0 — not the release
   slice of the story-mapping anchor); Issues for what the closing grill
   leaves open.
2. **Build v1 by hand**, in one PR: the `delivery` field in the requirement
   templates, `_system/workflows/implement.md`,
   `.claude/skills/implement/`, `delivery.py`, the warning lines in capture
   and clarify, a `CHANGELOG.md` entry, the commit-policy row in `CLAUDE.md`.
   Branch protection is set by a human in GitHub's settings.
3. **Back-fill FR-011:** set `delivery: implemented` with the trailer
   `Implements: FR-011 (back-fill)`; remove the ad-hoc tag and note on FR-011
   and FR-010. One finding to keep: FR-011's test checks nav and footer, not
   "route and search hits remain".
4. **First real run:** the dashboard badge and filter for `delivery`.
5. **Then** FR-007 and FR-006 (the arc42 schema).

## Open questions

- **Readiness gate.** Any status with an explicit go from the human (fits
  CON-003, everything stays draft), `review` and up, or `accepted` only?
- **Which types get the field?** Stories and use cases only, or also
  quality requirements and constraints? Do features and epics show a roll-up
  of their children instead of their own field?
- **Field values.** Are absent / partial / implemented / outdated / removed
  enough? May stories be `partial` too, or only use cases?
- **Decision record or changelog?** The new field is a `CHANGELOG.md` entry.
  Does it change a type's meaning enough to need a decision record too?
- **Typo drift.** Should the agent reset "no functional change" on its own
  (visible in the diff), or always ask first?
- **When to move to the full design?** Which signal tells us v1 is not
  enough — e.g. the first time we need it without git, or the first audit
  that asks for evidence per criterion?
