---
id: ISS-017
type: issue
title: How are IDs allocated when pages are created on parallel branches?
status: open
created: 2026-10-09
updated: 2026-10-13
sources: ["[[SRC-007-team-meeting-2026-10-12]]"]
related: ["[[GLO-003-capture]]", "[[GLO-004-inspect]]", "[[ISS-008-clarify-loop-is-referenced-but-undefined]]", "[[ISS-009-inspect-vocabulary-collides-with-constraint-type]]", "[[0029-rename-ingest-loop-to-capture]]", "[[0030-rename-audit-loop-to-inspect]]", "[[CON-003-systems42-is-built-with-systems42]]", "[[FR-003-configurable-requirements-hierarchy]]", "[[FR-009-decision-records]]"]
tags: [issue]
severity: major
kind: gap
raised-by: agent
resolved: null
---

# How are IDs allocated when pages are created on parallel branches?

**What's unresolved.** `CLAUDE.md` requires IDs of the form `TYPE-NNN` that
are "stable and never reused", and the agent picks the next free number in the
working tree. That works for a single writer. When two branches capture in
parallel, each sees the same "next free" number, and the collision only becomes
visible at merge time. Even then, Git does not report it, because the filenames
differ in their slug (`GLO-001-capture.md` vs `GLO-001-living-spec.md`). No
convention says how IDs are allocated across branches.

**Affects.** Every content type and every ADR; the `id:` field, filenames,
wikilinks and `_system/index.md`. Concretely, the pages renumbered in the
PR #2 merge: [[GLO-003-capture|GLO-003]], [[GLO-004-inspect|GLO-004]],
[[ISS-008-clarify-loop-is-referenced-but-undefined|ISS-008]],
[[ISS-009-inspect-vocabulary-collides-with-constraint-type|ISS-009]],
SRC-005, SRC-006, [[0029-rename-ingest-loop-to-capture|ADR-0029]],
[[0030-rename-audit-loop-to-inspect|ADR-0030]]. Also
[[CON-003-systems42-is-built-with-systems42|CON-003]]: dogfooding in a shared
repo makes parallel branches the normal case.

**Context / evidence.**
- 2026-10-09, merging `main` into PR #2 (`create-skill-for-capture-and-ingest-inspect`):
  `pg-bootstrap` (PR #6) and PR #2 both started from an empty wiki and both
  numbered from 001. GLO-001/002, ISS-001/002, SRC-001/002 and ADR-0028 meant
  different things on each side. Git reported only text conflicts in
  `_system/index.md` and `_system/log.md`. The human decided to keep `main`'s
  IDs and renumber PR #2's pages; see the `merge` entry of that date in
  `_system/log.md`.
- **The ID space also holds ghosts.** ADRs inherited from an earlier project
  still reference ISS-009 to ISS-016 (e.g. `ISS-009-worklist-stub-strategy` in
  ADR-0015/0017/0018, `ISS-010-context-diagram-projection-audit-loop` in
  ADR-0013/0018/0026, ISS-016 in ADR-0020), and the dashboard code cites
  ISS-010. None of these pages exist here. The renumbering assigned ISS-009 to
  a new page, so ISS-009 now means two things depending on where it is read.
  This issue took ISS-017 to stay clear of all referenced numbers.

- **Idea from the team meeting of 2026-10-12** ([[SRC-007-team-meeting-2026-10-12|SRC-007]]):
  *no IDs for requirements* — requirements are structured as a tree
  ([[FR-003-configurable-requirements-hierarchy|FR-003]]), so IDs are not
  needed; IDs possibly only for decisions ([[FR-009-decision-records|FR-009]]).
  The minutes word it as a decision, but the human clarified on 2026-10-13
  that the discussion is **not finished**: an idea, not an agreed requirement.
  It is a variant of option 5 below. It differs from the earlier inbox source
  `raw/backlog-requirements.md` (2026-10-10), which proposes IDs unique per
  component rather than globally (a variant of option 3).

**Options.**
1. **Renumber at merge, manually** (status quo) — no new machinery; error-prone, the collision is easy to miss because Git stays silent.
2. **Duplicate-ID check in CI / Inspect** — fail or flag when two files share a `TYPE-NNN`; catches collisions, doesn't prevent them. Combinable with any other option.
3. **Reserved ranges per branch or author** — e.g. each branch draws from its own block (ISS-100…, ISS-200…); no renumbering, but gaps and range bookkeeping.
4. **Placeholder IDs on branches, assigned at merge** — pages are created as e.g. `GLO-NEW-capture` and a script assigns real numbers when merging to `main`; clean sequence, requires tooling and rewrites links once.
5. **Non-sequential IDs** — slug-only, date-based or hash-based IDs; collisions practically impossible, but gives up the short, sortable `TYPE-NNN` form (an ADR-level change to the schema).
6. **Single writer** — captures happen only on `main`, one at a time; no collisions, but blocks parallel work.

Separately: decide whether the ghost references in the ADRs are retired (and their numbers reserved forever) or rewritten.

**Resolution.**
