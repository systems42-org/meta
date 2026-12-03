---
id: FR-021
type: functional-requirement
title: Move a requirement to another building block
status: deprecated
created: 2026-10-13
updated: 2026-12-02
sources: ["[[SRC-008-backlog-structuring-requirements]]"]
related: ["[[FR-020-block-scoped-requirement-ids]]", "[[ISS-017-id-allocation-across-parallel-branches]]", "[[FR-022-hierarchical-sub-indexes]]", "[[CON-001-human-decides-agent-proposes]]", "[[STK-002-requirements-engineers]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-020-block-scoped-requirement-ids]]"]
priority: Should
release: backlog
lane: platform
order: 2
goal: ["[[GOAL-003-current-spec-at-near-zero-maintenance]]"]
---

# Move a requirement to another building block

> [!note] Deprecated 2026-12-02
> The human decided against IDs per building block. IDs stay `TYPE-NNN`, and
> `metamodel-lint` catches collisions, see
> [[ISS-017-id-allocation-across-parallel-branches|ISS-017]].

## Story

As a [[STK-002-requirements-engineers|requirements engineer]] I want **to move a requirement to another building block in one atomic, deterministic step**, so that **I can restructure the spec to keep it readable and navigable for humans and the LLM without leaving broken links behind**.

> follows [[user-story-format]], [[INVEST]]

**Acceptance criteria.** (> follows [[acceptance-criteria]])

- **Given** `FR-DASH-007` is scoped to the Dashboard **when** the human approves moving it to the Tiles building block **then** it gets the next free ID in that block (e.g. `FR-TILE-001`), and its `id:`, filename and title heading match the new ID.
- **Given** the move is executed **then** every inbound wikilink in the vault points to the new ID, and children's `parent:` links are updated.
- **Given** the move is executed **then** the old ID is retired, never reused, and recorded on the moved page as an alias and a history note.
- **Given** the move is executed **then** the [[FR-022-hierarchical-sub-indexes|sub-indexes]] of both building blocks are regenerated.
- **Given** the same move is run twice on identical input **then** the result is identical (deterministic), and a failure leaves the vault unchanged (atomic).
- **Given** the agent finds a requirement in the wrong building block **then** it proposes the move, and only the human approves it ([[CON-001-human-decides-agent-proposes|CON-001]]).

## Hierarchy

- **Parent:** [[FR-020-block-scoped-requirement-ids|FR-020]].

> [!note] Rationale
> Human (2026-10-13): moving and renaming is an important step to make the whole system better readable and navigable, by humans and the LLM, so updating IDs is a spec improvement, not a cost. A move must be deterministic (tool-supported), not left to a non-deterministic LLM edit. The intended realisation is a script; that is a design choice, recorded here only as a note.

> [!note] Open points
> The functional-requirement and use-case templates have no `aliases:` field yet; adding it is part of the schema follow-up.
