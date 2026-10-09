# Log

Append-only. One entry per operation. Keep the prefix exact so the log is
greppable: `grep '^## \[' _system/log.md | tail -5`.

<!-- Format:
## [YYYY-MM-DD] <op> | <subject>
- terse list of pages touched / issues raised
-->

## [2026-10-06] bootstrap | Systems42
- `_system/wiki.yaml`: system_name already "Systems42" (matches the project itself); tagline left empty (human's choice).
- Created GOAL-001 (vision, Geoffrey Moore frame, drawn from `raw/Visions and Goals.md`, not yet formally ingested).
- Created GLO-001 (Living Spec), GLO-002 (Starter Kit) — seed glossary terms, drawn from `raw/Visions and Goals.md` and `raw/Additional Requirements.md` respectively, both still un-ingested in full.
- Ubiquitous language confirmed English (ADR-0005 already in force, no change).
- Handed off to `ingest.md` for the first real source below instead of a throwaway bootstrap stakeholder.

## [2026-10-06] ingest | Stakeholder Roles — Initial Version
- Grilled via `grill-requirements` before writing: human decided to merge "Software Architects" / "System Architects" into one STK page (STK-004, aliases on both names), and to draft full personas with inferred goals/concerns flagged as assumptions rather than leaving them empty.
- Created SRC-001 (provenance, sha256-recorded).
- Created STK-001 Business Analysts, STK-002 Requirements Engineers, STK-003 Product Owners, STK-004 Software/System Architects, STK-005 Development Teams, STK-006 IT Management, STK-007 Subject Matter Experts ("power users") — 7 pages from 8 source bullets (one merge).
- No Issues raised — all open questions were resolved via grilling in this session (architect merge; inferred-persona approach) rather than deferred.
- Archived source: moved `raw/stakeholder - initial version.md` → `raw/ingested/`, updated SRC-001 `origin:`.
- Open follow-up (not an Issue, just noted): `raw/Visions and Goals.md` and `raw/Additional Requirements.md` remain in the inbox, only partially drawn on (for GOAL-001/GLO-001/GLO-002) — a full ingest pass on each is still pending.

## [2026-10-07] ingest | Visions and Goals
- Pre-discussed with the human, then grilled via `grill-requirements` (5 questions): source "Purposes" were outputs (framework, single source of truth, method guide) → reframed as PAM outcome objectives; creators of Systems42 deliberately not a beneficiary.
- Created SRC-002 (provenance, sha256-recorded).
- Updated GOAL-001 vision: target group now IT management + analysts/REs/architects of medium-to-large, long-lived products; key benefit spec-driven development; human judgment as measure of all things.
- Created GOAL-002 Reliable specifications, faster (metric: time to review-ready spec); GOAL-003 Current spec at near-zero maintenance (effort per captured source); GOAL-004 Spec and code in sync (spec-first ratio; `[!assumption]` that sync reduces re-engineering and needs implementation in tandem); GOAL-005 Fast adoption (time to first captured source, ≤ 5 min); GOAL-006 Predictable change effort (estimate-vs-actual deviation; human-added for IT management).
- Beneficiaries per human decision: Product Owners on GOAL-002/003, Subject Matter Experts on GOAL-005.
- Created CON-001 Human decides, agent proposes (organizational); CON-002 Systems42 is open source (economic; free website + consulting/training as business-model context).
- Updated GLO-001 Living Spec: definition broadened (code sync optional), per human decision. Updated STK-006 (link to GOAL-006).
- Raised ISS-001 Open-source license not chosen (human deferred).
- `_system/wiki.yaml` tagline left empty (bootstrap decision stands), although the source offers "Where AI meets engineering discipline" — used as GOAL-001 `tile_claim` instead.
- Archived source: moved `raw/Visions and Goals.md` → `raw/ingested/`.
- Closing grill (asked directly; the `grilling` skill was not loaded in this session): "review-ready" = no open contradictions + fully traceable, definitions to come from BABOK / IREB / req42-arc42 → ISS-003 (which standard); GOAL-005 ≤ 5 min kept as stretch target, validate with first pilot user; missing baselines → single ISS-002.

## [2026-10-07] ingest | Assets & Team
- Grilled via `grill-requirements` (4 questions); no contradictions with existing pages.
- Created SRC-003 (provenance, sha256-recorded).
- Created STK-008 Founders and maintainers (Starke, Hruschka, Gerstbach; influence/interest high; not a goal beneficiary, consistent with the Visions and Goals decision); records req42 and arc42 as the assets they bring.
- Updated CON-002: maintainers finance the project; maintenance depends on consulting/training — accepted knowingly, kept as context, no risk Issue (human decision).
- Raised ISS-004 "asset" is ambiguous (human request); ISS-005 req42 blocks 09 Assets / 10 Teams excluded without any ADR rationale — human disagrees with the exclusion, decision deferred.
- GOAL-001 left unchanged: it already names req42/arc42 in the category clause; human confirmed the wording is fine.
- Archived source: moved `raw/Assets & Team.md` → `raw/ingested/`.

## [2026-10-07] ingest | Additional Requirements
- Grilled via `grill-requirements` (5 questions) plus the human's own corrections: BMAD/OpenSpec are competitors, not compatibility targets; input formats are capture requirements, not scope; this repo builds Systems42 (dogfooding).
- Created SRC-004 (provenance, sha256-recorded).
- Created GOAL-007 Faster product delivery with AI (most prominent objective; metric: lead time from agreed requirement to shipped feature); IDs kept stable, GOAL-001 vision now leads with it.
- Created FR-001 Order objectives by importance (story; requirement on Systems42 itself; priority Should = agent default) and FR-002 Multi-format source capture (feature; text Must, graphics/slides Should, audio Could).
- Created QR-001 Model independence (portability) and QR-002 Harness independence (compatibility; "AGY" assumed = Google Antigravity); both testable: false.
- Created CTX-001 Systems42 scope (Starter Kit ZIP + npm/npx, Users Guide, examples in scope; training/consulting out; BMAD/OpenSpec as related approaches).
- Created CON-003 Systems42 is built with Systems42 + ADR-0028; raised ISS-006 product vs. project content separation (submodule / subtree / export / template repo).
- Updated GOAL-001, GLO-002 (mpn/mpx → npm/npx, confirmed), CON-002 (consulting/training trigger rationale), ISS-002 (+GOAL-007).
- Archived source: moved `raw/Additional Requirements.md` → `raw/ingested/`. Inbox is now empty.
- Closing grill: QR-001/QR-002 result criterion = passes the audit without contradictions (not identical output); human's evidence recorded: a Claude Sonnet run ignored the req42 PAM structure. Pass thresholds (N harnesses / models) left open → ISS-007. FR-001 priority Should confirmed.
