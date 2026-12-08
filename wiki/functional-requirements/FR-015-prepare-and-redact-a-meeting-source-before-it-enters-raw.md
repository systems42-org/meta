---
id: FR-015
type: functional-requirement
title: Prepare and redact a meeting source before it enters raw
status: draft
created: 2026-10-13
updated: 2026-12-08
sources: ["[[SRC-007-team-meeting-2026-10-12]]"]
related: ["[[FR-002-multi-format-source-capture]]", "[[FR-014-capture-a-meeting-transcript]]", "[[DR-008-raw-inbox-ingested-archive]]", "[[CON-001-human-decides-agent-proposes]]", "[[STK-008-founders-and-maintainers]]"]
tags: [functional-requirement, idea]
stereotype: agile
level: story
parent: []
priority: Won't
lane: platform
order:
goal: []
---

# Prepare and redact a meeting source before it enters raw

## Story

> follows [[user-story-format]], [[INVEST]]

As a [[STK-001-business-analysts|business analyst]] I want **a helper that
transcribes meeting notes or recordings and lets me redact parts with little
effort before I put the result into `raw/`**, so that **confidential content —
customer data, off-the-record parts — is never stored, and not the whole
conversation ends up in the repository**.

**Acceptance criteria.** > follows [[acceptance-criteria]]
- Given a meeting recording or raw notes, when I run the helper, then I get a
  markdown transcript ready for the `raw/` inbox.
- Given passages that look like sensitive data, then the helper marks them and
  I decide per passage whether to keep or redact it.
- Given I finish, then only the redacted version is written; the unredacted
  input is not stored by the helper.

## Hierarchy

- **Parent:** none — it runs *before* capture, outside the wiki
  ([[DR-008-raw-inbox-ingested-archive|DR-008]]: what enters `raw/` is
  human-owned). Related to [[FR-002-multi-format-source-capture|FR-002]].

> [!note] Open points
> - An idea of Peter Gerstbach's ([[STK-008-founders-and-maintainers|STK-008]]),
>   not a decision; **Won't** for now (human, 2026-10-13).
> - Why Won't: the human wants it, but other work is more important now
>   (human, 2026-12-08).
> - Open: should Systems42 offer helpers that prepare a source before it enters
>   `raw/` at all? Such helpers could be added without end (human, 2026-12-08).
> - Merges two meeting items: "filter sensitive data before persisting" and
>   "temporary storage for confidential meetings".
