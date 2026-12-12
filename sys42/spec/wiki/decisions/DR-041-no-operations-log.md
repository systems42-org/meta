---
id: DR-041
type: decision-record
title: "No operations log: commits, source records and resolutions carry the history"
status: accepted
created: 2026-12-01
updated: 2026-12-03
sources: []
related: ["[[DR-006-provenance-records-location]]", "[[ISS-017-id-allocation-across-parallel-branches]]", "[[ACT-001-capture]]", "[[ACT-003-resolve]]"]
tags: [decision-record]
kind: architecture
decided: 2026-12-01
decision-makers: [Gernot Starke]
consulted: []
informed: []
drivers: []
amends: ["[[DR-006-provenance-records-location]]", "[[DR-031-product-export-via-allow-list-script]]"]
superseded-by: []
---

# No operations log: commits, source records and resolutions carry the history

> follows [[MADR]]

## Context and Problem Statement

Every operation appended an entry to `_system/log.md`, and
[[DR-006-provenance-records-location|DR-006]] made it the only home of
narrative. The team meeting in Munich on 2026-11-30 asked whether the wiki
needs that log at all ([meta#95](https://github.com/systems42-org/systems42/issues/95)).

Findings on 2026-12-01: 65 entries and 74 KB in two months, 85 of 292 commits
touched the file, and in 8 of 69 merges both sides had changed it. No code
read it. It duplicated commit messages, and it held three things found
nowhere else: the human's grilling and closing-round answers, the retired
IDs that capture needs to allocate the next ID, and source narrative. An
agent that read it for orientation loaded about 20,000 tokens.

## Considered Options

1. No log. The commit message is the entry, decisions live on their pages.
2. A slim log, one line per operation, with `merge=union` against conflicts.
3. One file per entry in `_system/log/`.
4. Keep the log as it is.

## Decision Outcome

Chosen option: **1, no log**, because it is the simplest and loads nothing
into an agent's context that the task does not need. Each item moves to the
place a reader already looks:

- **The run:** one commit, subject `<Operation>: <subject> (<main IDs>)`.
  `git log --grep '^Capture:'` lists the captures. The body is optional and
  never holds the only copy of a decision.
- **Grilling and closing-round answers:** the source record, under
  **Closing round** and **Decisions while grilling**
  ([meta#94](https://github.com/systems42-org/systems42/issues/94)).
- **An Issue's decision:** its **Resolution**. **Implement results:** the
  FR's delivery fields and the PR.
- **Retired IDs:** git history. Capture finds the highest ID ever used with
  `git log --all --name-only --format= -- wiki/ raw/sources/`.

The existing `_system/log.md` is deleted, not frozen. Git keeps its history.
Projects created earlier keep their own log until they delete it. `sync`
leaves it alone.

This amends [[DR-031-product-export-via-allow-list-script|DR-031]], whose
`new` no longer creates a log, and DR-006: narrative no longer belongs in `_system/log.md`. Its
provenance rule is unchanged, and the source record stays slim apart from
the two answer lists.

### Consequences

- Good: no merge conflicts on a shared log, no duplicate of the commit
  message, and decisions sit next to what they decided.
- Good: an agent reads history only when it asks git for it.
- Bad: older decisions recorded only in the log are reachable through
  `git show <commit>:_system/log.md`, which agents do not do on their own.
- Bad: the commit subject format is a convention that nothing checks yet.
