# Log

Append-only. One entry per operation. Keep the prefix exact so the log is
greppable: `grep '^## \[' _system/log.md | tail -5`.

<!-- Format (indented so the grep above does not match it):
    ## [YYYY-MM-DD] <op> | <subject>
    - Source / scope, grill gate, created, updated, issues, open questions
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

## [2026-10-06] capture | Capture — the new name for the former ingest loop
- Source: SRC-005 (raw/ingested/capture - the new name for the former ingest loop.md)
- Grill gate: run against an empty wiki; no glossary conflicts possible. "Spec chapters" read as req42 blocks (unconfirmed). Clarify referenced but undefined.
- Created: GLO-003-capture, ACT-001-capture, ISS-008-clarify-loop-is-referenced-but-undefined
- ADR: 0029-rename-ingest-loop-to-capture — workflow ingest.md → capture.md, log prefix now `capture |`; storage vocabulary (raw/ingested/, ingested-pages:, status: ingested) unchanged pending decision
- Schema touched: CLAUDE.md, _system/index.md, _system/README.md, workflows/{capture,bootstrap,audit,relations}.md, .claude/skills/{grill-requirements,requirements-wiki}/SKILL.md, docs/GETTING-STARTED.md
- Open questions put to the human (not yet Issues): spec chapters = req42 blocks?; where do normalised markdown copies live?; rename storage vocabulary too?; which stakeholders may trigger Capture?
- Not touched: "inspect" source still in the inbox (audit loop rename is a separate capture)

## [2026-10-06] capture | Inspect — the new name for the former audit loop
- Source: SRC-006 (raw/ingested/inspect - the new name for the former audit loop.md)
- Grill gate: run against GLO-003/ACT-001/ISS-008. Findings: "after capture" is an event trigger, not time-triggered; "certified intervals" read as *certain intervals*; "rules/guardrails/constraints" collides with the Constraint content type (→ ISS-009); author's own "(backlog?)" left open; source says *all* findings go to humans while inspect.md auto-fixes mechanical ones (deviation noted, not decided).
- Created: GLO-004-inspect, ACT-002-inspect, ISS-009-inspect-vocabulary-collides-with-constraint-type
- Updated: GLO-003-capture (links Inspect), ACT-001-capture (related), ISS-008 (second source, Inspect pages, Clarify source now in inbox)
- ADR: 0030-rename-audit-loop-to-inspect — workflow audit.md → inspect.md, log prefix now `inspect |`, relations.md retitled; `concept-cluster-audit.py` unchanged pending decision
- Schema touched: CLAUDE.md, _system/README.md, _system/index.md, workflows/{inspect,relations,capture}.md, .claude/skills/{requirements-wiki,capture}/SKILL.md, docs/GETTING-STARTED.md
- New: `/capture` slash command at .claude/skills/capture/SKILL.md (entry point to capture.md; no procedure of its own)
- `grilling` skill not among available skills — questions put to the human in chat instead
- Open questions put to the human (not yet Issues): is the list of Issues a "backlog" (collides with req42 Product Backlog; recommend no)?; may the wiki's Inspect auto-fix mechanical findings (recommend yes)?; canonical word for check rules — "guardrail"? (ISS-009); still open from SRC-005: spec chapters = req42 blocks?, normalised-markdown location, storage-vocabulary rename, which stakeholders trigger the loops?; add an `/inspect` skill mirroring `/capture`?
- Not touched: "Clarify - the third loop.md" still in the inbox (next capture; should resolve ISS-008)

## [2026-10-09] merge | main into create-skill-for-capture-and-ingest-inspect (PR #2)
- Both branches had numbered from 001 independently; IDs already on `main` kept, PR #2's pages renumbered to the next free IDs (human decision).
- Renumbered: GLO-001-capture → GLO-003, GLO-002-inspect → GLO-004, ISS-001-clarify-loop-… → ISS-008, ISS-002-inspect-vocabulary-… → ISS-009, SRC-001-capture-loop-definition → SRC-005, SRC-002-inspect-loop-definition → SRC-006, ADR 0028-rename-ingest-loop-to-capture → 0029, ADR 0029-rename-audit-loop-to-inspect → 0030.
- The two capture entries above were written before the merge; their IDs have been rewritten to the new numbers.

## [2026-10-09] issue | ID allocation across parallel branches
- Raised ISS-017 at the human's request, after the PR #2 merge showed that two branches numbering from 001 collide without Git noticing.
- Number chosen above every referenced ISS ID: ADRs inherited from an earlier project still cite ISS-009 to ISS-016 (pages absent), so the new ISS-009 from the PR #2 renumbering now shares its number with `ISS-009-worklist-stub-strategy`. Recorded in ISS-017, not fixed.

## [2026-10-09] issue | Several ADRs are requirements or conventions in disguise
- Raised ISS-018 at the human's request, based on two independent ADR audits (whole-repo code review + dedicated strict ADR audit) that converged on the same six verdicts.
- The six: ADR-0005 (policy rule: English), ADR-0010 (`aliases:` field), ADR-0015 (naming convention), ADR-0017 (`lane:` field), ADR-0029/0030 (loop renames).
- Root cause recorded: ADR-0001's "every structural decision" and CLAUDE.md's "never invent fields without an ADR" route non-architectural change through the ADR gate; no lighter changelog channel exists.
- Recommendation to the human (decision pending): harden ADR-0001 with the three-part test (cross-cutting, expensive to reverse, alternatives weighed) and introduce a schema changelog for field/naming/rename records.

## [2026-10-10] adr | ADR-0031 product export via allow-list script (resolves ISS-006)
- Trigger: the first real-world validation project needed a fresh wiki carrying the method but none of Systems42's own requirements, and a way to pull method fixes forward.
- Created ADR-0031; ISS-006 resolved with its option 3 (export step), status `resolved`, resolution recorded on the page.
- Added `_system/scripts/new-project.sh` (`new <dir> --name … [--tagline …]`, `sync <dir>`), its smoke test `_system/scripts/test-new-project.sh` (71 checks, green), and the `new-project` skill in `.claude/skills/new-project/`.
- ADRs are inherited on `new` and never synced; `sync` reports the gap. Method files are read-only in spawned projects; findings about the method come back here as `raw/` sources.
- Dashboard: replaced the placeholder eye artwork (`etsu-logo.png`, `etsu-favicon.png`) with the Systems42 mark (`systems42-logo.svg`, `systems42-favicon.png`) in hero, topbar and favicon; `.hero-mark` no longer needs the `--plate` backing. Dashboard tests 24/24 green. Bootstrap step 1 and the dashboard README updated to name the new files.

## [2026-10-10] adr | ADR-0032 dashboard short nav, single brand on home, ⌘K search
- Human review of the home page after the logo swap: mark + name appeared twice (topbar brand over the hero); nine nav entries too many; search shortcut should be ⌘K, not `/`.
- Nav cut to Goals · Stakeholders · Backlog · Quality · Issues; Scope, Glossary, ADRs and the req42 page moved to a footer link row and remain on the home tiles. Topbar brand omitted on `/` only. ⌘K (Ctrl K elsewhere) focuses search; placeholder shows the platform key.
- `tests/test_home_layout.py` gained a test pinning all four; dashboard tests 24/24 green. Dashboard README navigation section updated.

## [2026-10-10] schema | Commit policy by status
- Added a "Commit policy" section to CLAUDE.md: drafts and Issues go straight to `main`; promotions to `accepted`/`deprecated` and schema changes (`CLAUDE.md`, `_templates/`, `_system/`) go via PR; edits to `accepted` pages drop back to `review` or take a PR.
- No ADR: fails ISS-018's reversibility test (one-line policy, trivially reversed), so it lives in the schema layer. Rationale for the PR description.

## [2026-10-11] docs | CHANGELOG, make new/sync, guide refresh; .obsidian added to the product
- Added root `CHANGELOG.md` (Keep a Changelog, product changes only; decisions stay in ADRs, operations here) and shipped it via the allow-list.
- `Makefile`: `make new TARGET= NAME= [TAGLINE=]` and `make sync TARGET=` wrap `new-project.sh`, with usage errors when arguments are missing.
- Found `.obsidian/` (vault settings the guide relies on) missing from the allow-list — added as a merged directory, workspace state excluded; ADR-0031 carries the amendment note; smoke test extended (73 checks, green).
- `docs/GETTING-STARTED.md`: tree updated (scripts, dashboard app, four skills, CHANGELOG, Makefile); stale `reset.sh` section replaced by "Starting another project (or starting over)"; ⌘K noted. Root README and `_system/README.md` point at the new script and changelog.

## [2026-10-11] dashboard | three-area restructure (ADR-0033)
- Home: Requirements / valley / Architecture, Commons below; area pages /req42 /arc42 /commons; section routes unchanged.
- Settings: `_system/dashboard.yaml` hide list, Configure dialog (facilitator only); menu replaces footer buttons; /help.
- Spec `docs/superpowers/specs/2026-10-11-three-area-dashboard-design.md`, plan `docs/superpowers/plans/2026-10-11-three-area-dashboard.md`.

## [2026-10-13] capture | Team meeting decisions, 2026-10-12
- Source: SRC-007 (`raw/entscheidungen-meeting-12-10-2026.md`, German minutes; Starke, Gerstbach, Hruschka). Captured on branch `meetings/2026-10-12` so source and consequences merge to `main` in one step (human).
- Grilled with `grill-requirements` (9 questions, all answered). Priority mapping agreed: Hoch → Should, Mittel → Could, with Musts set explicitly.
- Created: FR-003 … FR-018 (features FR-003 hierarchy, FR-006 arc42, FR-009 decision records, FR-010 dashboard, FR-016 spec inspection; stories beneath), GLO-005 decision record.
- Updated: FR-002 (child FR-014, related FR-015), CON-003 (working agreements: draft-only for now, coordination on `main`; CLAUDE.md unchanged), ISS-017 ("no IDs for requirements" recorded as an idea, discussion not finished; still open), ISS-018 (→ in-progress; ADR review decided, rule hardened together with FR-009; ADR-0004 named as candidate).
- Not captured, on purpose: semantic anchor library and "LLM knows the anchors" (already exist; move out of ADR-0004 during the ADR review); dashboard settings "in a database instead of a cookie" (out of date — the hide list is already server-side in `_system/dashboard.yaml`); "Commons/System" naming (area stays Commons). "PEM" in the minutes read as PAM.
- Schema untouched: ADR-0012, ADR-0033, templates and CLAUDE.md change only when FR-003/FR-006/FR-009 are implemented, by PR.
- Closing questions (in chat; `grilling` skill not among available skills) both answered: FR-010 Must confirmed; new stakeholder STK-009 Workshop facilitator (a role, often the same person as a BA or RE), used by FR-011.
- Issues raised: none.
- Inbox still holds `raw/backlog-requirements.md` (refines FR-003 and ISS-017) and `Clarify - the third loop.md`.

## [2026-10-13] capture | Backlog structuring requirements
- Source: SRC-008 (`raw/backlog-requirements.md` → `raw/ingested/`). Grilled with `grill-requirements` (11 questions) before writing; closing round in chat because the `grilling` skill is not registered in this session.
- First captured locally as SRC-007/GLO-005…/FR-003…FR-009 in parallel to the team-meeting capture (PR #14); the push was rejected and the two collided in IDs **and** content (ISS-017's second recorded collision). Human decision: `main`'s pages are canonical; this capture was rebuilt on top as one commit.
- Decisions: arc42 prerequisite as a constraint binding every project and Systems42 itself; "component" = arc42 building block; req42's 12 chapters are "req42 sections", never "building blocks"; goal level (Cockburn) and scope independent, exactly one scope building block per use case; hierarchy 2–4 levels, default Epic → Feature → Story; presets Cockburn goal levels **and** Use Case → Activity → Subactivity (meaning of "Activity" open on ISS-019); per-block hierarchy Could; IDs `TYPE-BLOCK-NNN` for FRs and use cases only, duplicate-ID check in Inspect; a move gives a new ID, atomic and deterministic; sub-indexes a logical tree generated from frontmatter, no folders; QR-003 numbers confirmed.
- Created: GLO-006 … GLO-012, CON-004, FR-019 (story under FR-003), FR-020, FR-021, FR-022, QR-003, ISS-019 (at the human's request; extended with the "Activity" meaning and "why stored activity models?", for Hruschka/Starke).
- Merged into existing: FR-003 (2–4 levels, presets, rejected business-process layer, req42 note, schema follow-ups), FR-004 (default, presets, two-level AC), FR-005 (one scope building block per use case, scope ⟂ goal level).
- Updated: FR-006, FR-007 (link CON-004), ISS-017 (option 7, second collision, human position on IDs), STK-008 (link ISS-019).
- Schema follow-up: wording "building blocks" → "req42 sections" in a separate PR now; ADR-0012 supersession, use-case template levels, `aliases:` on FR/UC templates, ID and index rules, req42 mapping table wait for ISS-017 and ISS-019.

## [2026-10-13] schema | req42 "building blocks" → "req42 sections"
- Follow-up of the SRC-008 capture: "building block" is reserved for arc42 (GLO-006); req42's 12 chapters are "req42 sections" (GLO-008), human decision.
- Reworded: CLAUDE.md (plus a one-line rule), `_system/anchors/req42.md`, `README.md`, `story-mapping.md`, `_templates/goal.md`, ADR-0007, `docs/req42/README.md`, `_system/index.md`, ISS-004, ISS-005, STK-008, GLO-003, the dashboard's empty-section hint; GLO-008 and FR-003 notes updated.
- Left as historical wording: other ADR bodies, `docs/superpowers/` plans/specs, code comments and identifiers (`req42_block.html`, `app.py`).

## [2026-10-13] schema | Capture skill: final report separates open decisions from uncaptured sources
- Human feedback after the SRC-008 capture: "still open" mixed recorded-but-undecided Issues with inbox sources nobody had captured.
- `.claude/skills/capture/SKILL.md` § "Done means": report created/updated pages, open decisions (open Issues, who decides), parked follow-ups (and where noted), not-yet-captured inbox sources; say so when every grilling question was answered.
## [2026-10-15] capture | Additional requirement types
- Source: SRC-009 (`raw/requirement-types.md` → `raw/ingested/`). Grilled with `grill-requirements` (10 questions, one at a time) before writing; closing round (7 questions) in chat because the `grilling` skill (`.agents/skills/grilling/`) is not registered in this session.
- Decisions (human): backlog now, schema later; canonical terms "requirement notation" (not "type", reserved for content types) and "requirements schema" (bundle of backlog axis + notation; "style" = variant within a notation, e.g. Cockburn style); one schema per project, overridable per building block, and the same setting as FR-004's vocabulary; five schemas: agile, use case, EARS, prose (its own schema, not an EARS fallback), data (report brief + metric definition); rationale in every schema, agile via "so that"; EARS/prose hierarchy Feature → Requirement; mandatory parts are required sections, enforced advisorily; report behaviour in the project's default schema; priorities feature Should, UC/EARS Should, prose/data Could; goals GOAL-002, GOAL-007; success metric = share of requirements an agent can act on without asking or guessing.
- Created: GLO-013, GLO-015, GLO-016, GLO-017, GLO-019 (GLO-014 and GLO-018 skipped: referenced as examples in ADR-0020/0021), FR-023 (feature), FR-024 … FR-027 (stories), ISS-020.
- Updated: FR-003 (sibling FR-023), FR-004 (AC: the choice is a whole schema), FR-019 (AC for Reporting on the data schema; its open point on a reporting approach answered), GLO-011 (axis = hierarchy half of a schema), ISS-019 (SRC-009 evidence, stays open), ISS-003 (option 5: ISO/IEC/IEEE 29148).
- Issues raised: ISS-020 (metric definition vs glossary term; the human chose to leave it open).
- Parked schema follow-up, noted on FR-023: per-schema templates, rationale field, EARS and Cockburn use-case anchors, `CLAUDE.md` type table, by PR when built (with FR-003's ADR-0012 supersession).

## [2026-10-16] capture | Clarify — the third loop
- Source: SRC-010 (`raw/Clarify - the third loop.md` → `raw/ingested/`). Grilled with `grill-requirements` (2 questions, one at a time) before writing; no separate closing round, as nothing was left unanswered.
- Decisions (human): Clarify is the third loop, the Issue list its input (ISS-008 option 3); a feature FR is added (priority Should is the agent's default, not confirmed).
- Created: GLO-020, ACT-003, FR-028.
- Updated: GLO-003, GLO-004, ACT-001, ACT-002 (Clarify links replace "not yet captured" notes), ISS-008 (resolved).
- Issues raised: none.
- Parked: wiki-side `_system/workflows/clarify.md` and any `CLAUDE.md` mention of the third loop, by PR; ADR-0029/0030 still describe Clarify as an open Issue (historical).

## [2026-10-17] harvest | isaqb-atrium
- Patch: `new-project.sh harvest` against a fresh clone of systems42-org/isaqb-atrium @ df84163 (50 files, 68 hunks), sorted hunk by hunk with the human.
- Taken (human): the data-model umlaut fix (atrium 6afd089: transliterated identifiers, title as mermaid class label, 3 tests) and the generic `/about` page (atrium 0911c81: `about:`/`about_label:` in `wiki.yaml`, `docs/` mounted read-only, `test_about.py`). The `index.html` and `style.css` hunks were split by hand to keep the Systems42 mark; added the commented `about:` keys to `new-project.sh` and `_system/wiki.yaml`, the dashboard README section and a CHANGELOG entry.
- Left in atrium (project-specific): brand marks, favicon and `docs/atrium-brand/`, compose project rename, README, its German-titles Language convention (atrium ADR-0005/0006) in `CLAUDE.md`, capture workflow, skills and templates, `raw/` hidden in Obsidian. No atrium ADR is a method decision to re-record.
- Dropped (outdated in atrium): "building block" wording reverted by meta's "req42 section" rename, and the older capture-skill report.
- Deferred: the `grilling` skill is not on the product allow-list (`.agents/skills/`) and not discoverable under `.claude/skills/`; atrium worked around it with a symlink (atrium dee71e4).
- Gap noted: project overrides of method files (language convention, branding) have no home that survives `sync`.

## [2026-10-17] schema | FR-009 decision records; ISS-018 resolved
- Grilled with `grill-requirements` (7 questions, one at a time) before building; decisions recorded in DR-034.
- Decided (human): one register for all decisions, `wiki/decisions/`, `DR-NNN`; ADR-NNNN kept its number as DR-NNN with `aliases: [ADR-NNNN]`; full MADR shape with optional `decision-makers` (names), `consulted`, `informed`; decisions do not ship to spawned projects; shipped Markdown cites no decision and states its rules in place, code comments may cite DR-NNN; the three-test rule worded as in `CLAUDE.md` § Decisions.
- Created: `_system/anchors/madr.md`, `_templates/decision-record.md`, DR-001 … DR-033 (26 migrated records; DR-001 deprecated), DR-034, CON-005.
- Re-filed instead of migrated: ADR-0005 → CON-005; ADR-0010, 0017, 0029, 0030 → `CHANGELOG.md`; ADR-0015 → `story-mapping` anchor; ADR-0020 dropped (predecessor project). ADR-0026 was first classed as foreign too, but the dashboard implements its schema (`tier:`, short labels, flow table), so it stays as DR-026.
- Updated: `CLAUDE.md` (type table, Decisions convention, field rule, commit policy, index rule), templates, anchors, workflows, skills, `docs/GETTING-STARTED.md`, READMEs, `new-project.sh` + test, dashboard (C7 Decisions at `/decisions`, A6 removed, `/adrs` redirects), CHANGELOG, index (Decisions section), GLO-005, FR-001, FR-009, STK-002, ISS-005, ISS-018 (resolved); ADR links across `wiki/` rewritten to DR links.
- Open for an inspect run (human): requirement fragments inside DR-025/DR-032 and similar; the sections diagram SVG on `/help` still draws A6.

## [2026-10-18] capture | Dashboard shut down in Firefox although the page was open
- Source: SRC-011 (`raw/dashboard-firefox-shutdown.md` → `raw/ingested/`). Grilled with `grill-requirements` (5 questions, one at a time) before writing; no separate closing round, as nothing was left unanswered.
- Decisions (human): desktop and mobile browsers (Firefox, Chrome, Edge, Safari; iOS Safari, Android Chrome); "current" = latest two stable major versions; measure = pages usable, dashboard stays up while a page is open (incl. Back/Forward, reload, 5 min background), stops ≤ 30 s after the last page closes; verified by a manual check before each release for now; priority Must for all.
- Created: QR-004.
- Updated: FR-010, STK-009 (related links).
- Issues raised: none.
- Agent's choice, not confirmed: ISO 25010 attribute portability (adaptability). The bug fix itself is on branch `dashboard-bfcache-heartbeat` (code, not wiki).

## [2026-10-19] harvest | isaqb-atrium: explicit metamodel, /metamodel page, block 04 rename
- Taken from isaqb-atrium (spawned from meta @ 2cd459e) by cherry-picking its method commits onto main, not via the harvest patch: main had moved on (decision records, C7, A6 removed), and the patch would have reverted that. `_system/metamodel/` was outside meta's allow-list, so the patch could not carry it anyway.
- 2c81046 (its ADR-0007): req42 block 04 "Functional Requirements" — a rename, so a CHANGELOG entry, no DR.
- 4680011 + 0986b78 (its ADR-0008): `_system/metamodel/`, `metamodel-lint.py`, allow-list entry → DR-035. Adapted: decision-record type, `amends` / `superseded-by` relations, C7 Decisions, A6 dropped, ADR cites → DR numbers; lint now also requires a type page per template.
- 3604e68: dashboard `/metamodel` page, help section, `METAMODEL_DIR` mount; links decision records instead of `/adrs`.
- Left in the project: atrium brand, README, compose name, its ADR-0004/0005/0006 (WordPress source, German content and titles), the vendored `grilling` skill, `.obsidian` settings.
- Next: after the merge, `make sync TARGET=../isaqb-atrium` (the project still has `_system/adr/`, so run `migrate-decisions` first).

## [2026-10-19] harvest | isaqb-atrium: arc42 building blocks and decision drivers
- Built in isaqb-atrium (its DR-009, plan in `docs/superpowers/plans/`), cherry-picked here: building-block type (A2), relations drivers / uses / shaped-by, projections bb-tree / whitebox / addressed-by, `arc42` anchor, templates, dashboard (A2 view, white box, Drivers / Shaped by / Used by / Addressed by, drivers on `/decisions`, glossary layer), `Page.id` falls back to the file name.
- Re-recorded as DR-036. Docs: CLAUDE.md type table (15 types), capture.md, help, requirements-wiki skill, CHANGELOG.
- CLAUDE.md no longer links meta's own GLO-006/GLO-008: shipped, those IDs mean other terms in a project.
- Left in the project: atrium's language rules, its DR numbering and content.
## [2026-10-24] schema | Harness-neutral schema and skill locations (DR-037)
- Why: Claude Code never saw `grilling` (it sat in `.agents/skills/` only), spawned projects shipped without it, and the contract test passed anyway. QR-002 asks for one method across Claude Code, Copilot, Codex, AGY and OpenCode.
- Decided (human): the open-convention locations are canonical, Claude stays the primary tested harness; recorded as DR-037 (draft), on branch `harness-neutral-skills` for testing before it becomes a PR.
- Moved: `CLAUDE.md` → `AGENTS.md` (the schema); new one-line `CLAUDE.md` (`@AGENTS.md`). `capture`, `grill-requirements`, `new-project`, `requirements-wiki` → `.agents/skills/`; `.claude/skills/<name>` are now symlinks to all four. Removed the vendored mattpocock/skills `grilling`, `grill-me` and `grill-with-docs` (human: focus on our own skills; git history shows `grilling` was meant as the closing round since the first commit, but it was never invoked in a Claude Code session here). The closing-round format is now in `capture.md` step 6.
- Updated: AGENTS.md (Harnesses and skills section, commit-policy row, closing round instead of the `grilling` skill), skills (schema references, harness-neutral wording), `capture.md` (skill path, closing round written out in step 6), `bootstrap.md`, the functional-requirement template, READMEs, `docs/GETTING-STARTED.md`, dashboard help, `.obsidian/app.json`, `new-project.sh` (+ test: links, migration of old real skill folders; `harvest` stages both sides with the shipping excludes and diffs them with `git diff --no-index`, so links stay links and a skill edit is patched once — the old `diff -ruN` followed the links and produced a patch `git apply` refused), `test_skill_contract.py` (discoverability), CHANGELOG, index.
- Checked: OpenCode 1.18.29 reads a skill linked into both folders once, with a duplicate-name warning; Claude Code picked up a skill through its new link in the same session.
- Not changed: historical decision records, issues and log entries that mention `CLAUDE.md` describe their time. AGY left out until its skill path is known.
- Tested manually (human, 2026-10-24) in Claude Code and Codex: skills discovered (the four own skills, no `grilling`/`grill-me`), schema loaded via `AGENTS.md`, and `/capture` in a freshly spawned test project ran `grill-requirements` first and closed with the new numbered closing round. `harvest` not tested by hand; `test-new-project.sh` covers it.

## [2026-10-27] capture | Functional requirements: separate level and notation
- Source: SRC-012 (`raw/functional-requirement-level-and-notation.md` → `raw/ingested/`), sha256 recorded. Grilled before writing; the human confirmed one FR type with notation-specific levels, explicit per-FR notation override, `kite | sea | fish`, `FR-` IDs for new use cases, separate `concerns` and `drives` relations, and `requirement notation` as the canonical term.
- Created: SRC-012 provenance record; draft DR-038.
- Updated: FR-003, FR-004, FR-005, FR-019, FR-023–FR-027; GLO-007, GLO-009, GLO-011, GLO-013, GLO-015–GLO-017, GLO-019; ISS-019 (use-case/type and level questions settled; Activity Models versus Activity Diagrams remains open), ISS-020 (terminology only; question remains open); index.
- Issues raised: none. Existing ISS-009, ISS-019 and ISS-020 remain open for their recorded questions.
- Follow-up fixes (2026-10-27, review of this capture): `[[AGENTS.md]]` and the CON-003 link in FR-023 repaired (the capture had renamed the CON-003 target to a file that does not exist); GLO-011 now links GLO-007 (building-block level) instead of GLO-006; DR-038 names Peter Gerstbach as decision-maker and states that it is not realized yet. FR-004: the two-level criterion no longer says "Jira-style" and uses a custom notation. DR-038 shortened to the decision itself; precedence of notations, custom notation files and concerns/drives now only link to FR-003, FR-004, FR-005, FR-019 and FR-023. GLO-013 no longer carries the aliases `requirements schema` / `requirement schema`; they live on GLO-015, which stays as the synonym page.
- `stereotype:` stays in the FR frontmatter on purpose: only the requirements are defined here, the type change comes with the implementation PR.
- Parked: metamodel/template implementation follows DR-038 by PR; the Activity Model versus Activity Diagram choice remains open for Hruschka/Starke on ISS-019.

## [2026-10-27] capture | Implement — the fourth loop (v1)
- Source: SRC-013 (`raw/Implement - the fourth loop.md` → `raw/ingested/`), sha256 `78a927e00d2a77edabf1991d62bcfc8c88c810aa90b9c1898108a9d3bb2ea231`. Grilled before writing; delivery applies to directly implementable FRs, `partial` only to use-case slices, same-day checks use a timestamp, Git supplies the baseline commit, and criterion-level tracking is the trigger for revisiting the full design.
- Created: SRC-013; draft GLO-021–GLO-024, ACT-004, FR-029–FR-034.
- Updated: ACT-001–ACT-003; FR-005, FR-007, FR-010, FR-011, FR-016; index.
- Closing round: priorities confirmed (FR-029–FR-033 Should; FR-034 Could). FR-011 test-coverage concern retained as a verification hint, not an Issue. Human confirmed branch protection is not configured and requested no follow-up; Implement PRs still require human review and merge by workflow.
- Issues raised: none.

## [2026-10-27] implement | Implement Loop v1
- Implemented one FR type with notation-defined levels, migrated the 34 existing FR pages, moved use-case support into Cockburn notation, and removed the standalone use-case type/template and altitude construct.
- Added the harness-neutral implement skill and workflow, Git-based active-delivery drift checker, delivery warnings in Capture/Clarify/Inspect, dashboard badges/filter, and project-specific notation sync behavior.
- Backfilled [[FR-007-record-the-level-1-building-block-view|FR-007]] and [[FR-011-configure-what-the-dashboard-shows|FR-011]] as implemented after code review. Left [[FR-005-link-a-requirement-to-a-building-block|FR-005]] without a delivery record because its `concerns` relation is missing; `drivers` is not equivalent.
- Updated [[DR-038-functional-requirement-notations-and-levels|DR-038]] implementation status. Schema linter, Python syntax compilation, and `git diff --check` passed. Dashboard test suites were not run.

## [2026-10-27] schema | Functional requirement type consolidation review
- Kept `UC-` mapped to functional requirements for migrated pages with stable legacy IDs; new requirements use the `FR-` template. The skill contract no longer points to the Implement skill before that skill is present.
- Verified on `fr-type-consolidation`: dashboard test scripts, metamodel lint and `test-new-project.sh` all pass. The earlier implementation entry's test note records the state at its original commit; this review entry records the subsequent verification.

## [2026-10-28] schema | FR type consolidation: review fixes
- Acted on two reviews of PR #29. Moved delivery tracking (fields, lint, dashboard filter and badges, Capture/Inspect steps, FR-007/FR-011 delivery records) back to the Implement loop work; Inspect no longer calls a script this PR lacks.
- Sync refuses projects with `stereotype:` FRs or `wiki/use-cases/` pages; the new `migrate-requirements` command upgrades them and repoints path-qualified links to moved use cases. `_system/notations/` ships only its README, so sync no longer overwrites project notations. Docker mounts the folder.
- Notation files are now page templates with level markers; the use-case notation gained `scope-building-block`, Rationale, Extensions and Minimal guarantee. FRs gained `building-blocks:`. Lint requires notation, level and non-empty required fields, and checks scoped anchors and markers.
- Correction to the `implement | Implement Loop v1` entry above: this branch does not contain the implement skill, workflow, drift checker, delivery warnings, dashboard delivery badges or the FR-007/FR-011 backfill; those stay with the Implement loop PR.
- Updated [[DR-038-functional-requirement-notations-and-levels|DR-038]] and [[ISS-019-use-cases-folder-redundant|ISS-019]]; FR-029 and FR-031 notes no longer call the consolidation pending.
- Not covered: building-block notation defaults ([[FR-019-choose-a-hierarchy-per-building-block|FR-019]]) and the report-brief notation ([[FR-027-specify-an-information-need-as-report-brief-and-metric-definitions|FR-027]]).
- Metamodel lint, all dashboard test scripts and `test-new-project.sh` pass.

## [2026-10-28] capture | Dashboard building block
- Source: [[SRC-014-dashboard-building-block|SRC-014]]; the original note committed as `ea6abe3` was archived unchanged to `raw/ingested/dashboard-building-block.md`, sha256 `367bbd9bd434ba22afb88b6586efb90ec982d155c4ff47d43082d9e8071fa1bd`.
- Grill gate: the human confirmed Dashboard sits directly under [[CTX-001-systems42-scope|the Systems42 context]], with no enclosing Systems42 building-block page. Related level examples were aligned with this placement.
- Created: draft [[BB-001-dashboard|BB-001 Dashboard]] and the source record. FR-010–FR-013 each record a `building-blocks` assignment; BB-001 lists them as `drivers`. These links express responsibility, not verified delivery.
- Updated: [[FR-005-link-a-requirement-to-a-building-block|FR-005]], [[FR-010-requirements-dashboard|FR-010]], [[FR-011-configure-what-the-dashboard-shows|FR-011]], [[FR-012-visualise-the-requirements-hierarchy|FR-012]], [[FR-013-hide-cross-references-and-metadata|FR-013]], [[GLO-006-building-block|GLO-006]], [[GLO-007-building-block-level|GLO-007]], [[GLO-010-scope-building-block|GLO-010]], and the index. Existing requirement IDs and maturity statuses were retained.
- Closing round: the human chose to leave the Dashboard block code unset. All closing questions were answered; no Issues were needed. Block-scoped numbering remains separate work under [[FR-020-block-scoped-requirement-ids|FR-020]], noted on BB-001 and GLO-006.
- Verified: metamodel lint, building-block dashboard tests, live-wiki route rendering, top-level placement, four assignment/driver pairs and their Addressed by panels, link/provenance consistency, and the archived source hash.
- Delivery: captured on `fr-type-consolidation`, alongside the schema changes that provide the relations being exercised; nothing pushed.

## [2026-10-28] inspect | Dashboard capture review follow-up
- The human adopted the review suggestions: a whole-system use case may scope to the context, [[BB-001-dashboard|Dashboard]] keeps only [[FR-010-requirements-dashboard|FR-010]] as its driver, and new-project indexes need a Building blocks heading.
- Updated `scope-building-block` to allow either one building block or one context, with exactly one target in total. `building-blocks` assignments remain building-block-only. Aligned the use-case notation, [[FR-005-link-a-requirement-to-a-building-block|FR-005]], [[GLO-007-building-block-level|GLO-007]] and [[GLO-010-scope-building-block|GLO-010]].
- Amended draft [[DR-038-functional-requirement-notations-and-levels|DR-038]] with the context-versus-whole-system-block choice and its rationale; updated [[SRC-014-dashboard-building-block|SRC-014]] provenance links and the changelog.
- [[BB-001-dashboard|BB-001]] now lists only [[FR-010-requirements-dashboard|FR-010]] in `drivers`; FR-010–FR-013 retain their `building-blocks` assignments. Updated the block explanation and index. The block code remains unset.
- Added the Building blocks heading to the new-project index generator and its existing check; extended the metamodel graph check to cover context scope while retaining building-block-only assignments.
- No Issues were needed: the human supplied the choices in the review request. The original source and earlier log entries were left unchanged.
- Provenance: [[SRC-015-dashboard-scope-and-traceability-review|SRC-015]] records the human-approved review from this chat; there is no separate source file to archive. All review choices were settled by the request, so no further questions or Issues were needed.
- Verification: all 36 dashboard test scripts, metamodel lint, the new-project/sync suite, whole-system and component scope rendering, one-driver/four-assignment checks, original source hash, append-only log and diff checks passed.

## [2026-10-28] inspect | Archive Dashboard review provenance
- At the human's request, wrote `raw/ingested/dashboard-scope-and-traceability-review.md` to archive the three choices already approved in the chat. No requirements or scope choices changed.
- Updated [[SRC-015-dashboard-scope-and-traceability-review|SRC-015]] to point to that file with sha256 `0ced74fc53e69808e317b457453cb82a39f1159cfab5545ef77eb4b5d6769673`; updated its index entry. This supersedes the earlier note that no separate source file existed.
- Verified that the origin file exists, its hash matches, the source record renders, and prior log entries remain unchanged.

## [2026-10-29] decision | DR-038 amendment: Agile features and stories under a use case
- Trigger: testing the sync of PR #29 into isaqb-atrium. Its DR-011 amendment lets features and stories refine a use case; under PR #29 they became orphans.
- The human chose to allow the edge (sea/fish use cases only, never from an epic) while preferring a use case's own flows as slices. Recorded as an amendment in [[DR-038-functional-requirement-notations-and-levels|DR-038]].
- Method follow-up in the same PR: rel-parent, type-functional-requirement, proj-story-map, notation-use-case, rule-fr-traces-to-goal, AGENTS.md, CHANGELOG; dashboard places such use cases as roots and shows "Realized by".
- Also in the PR: `aliases` is an optional universal field, so the stricter FR lint accepts it (isaqb-atrium carries it on every page).

## [2026-10-31] inspect | Align Implement specification before the evolution Capture
- At Peter Gerstbach's request, prepared the existing specification changes from `implement-delivery-loop` at `892508e` on updated `main`: [[FR-031-track-requirement-delivery|FR-031]] and [[GLO-023-implementation-baseline|GLO-023]]. The versions are copied exactly, including their existing sources and dates; this is a transfer of already documented criteria and terminology, not a new Capture.
- Requirements-wiki/grill check: compared the two branch versions with the existing main pages, [[FR-032-detect-requirement-drift|FR-032]], [[DR-038-functional-requirement-notations-and-levels|DR-038]], and the branch's 2026-10-28/29 review and decision entries. The active baseline survives an outdated transition; a use case cannot be implemented while its refining stories are not, and an outdated refining story triggers a human recheck. No new semantic choice or Issue was needed for this bounded transfer; the draft maturity and existing source originals remain unchanged.
- Updated the two catalog entries. Delivery/backfill metadata, implementation reports, product code, schema and workflows remain outside this transfer. The FR-013 experiment stays on `implement-delivery-loop-test`; the new three-phase source remains in the raw inbox and has not been captured.
- Peter Gerstbach requested a diff before committing. These edits are prepared for that review; no commit, push or PR update is performed at this step.
- Peter Gerstbach subsequently approved the requirement and glossary changes. Their content remains identical to the reviewed diff; the new raw source is being shortened separately and is excluded from this specification transfer.

## [2026-11-17] schema | Unify domain terms

- Recorded DR-039, migrated Meta term IDs and adapted both dashboard views for #36.

## [2026-11-19] inspect | Remove references to dashboard code (#38, step 2)

- meta no longer holds the dashboard code; it lives in [systems42-dashboard](https://github.com/systems42-org/systems42-dashboard). Removed every `_system/apps/dashboard/` path from the wiki: [[BB-001-dashboard|BB-001]] (`location:` is now the repository, plus a Location section), [[DR-018-projections-from-typed-edges|DR-018]], [[DR-022-dashboard-self-shutdown-lifecycle|DR-022]], [[DR-023-glossary-term-network-force-graph|DR-023]], [[DR-024-graphical-brand-requirements|DR-024]], [[DR-025-dashboard-req42-home-and-visual-identity|DR-025]], [[DR-035-explicit-metamodel|DR-035]], [[DR-037-agents-md-and-agents-skills-as-canonical-locations|DR-037]].
- Decision records whose bodies name dashboard files (`tests/…`, `static/…`, `catalog.py`) say at the top that those paths refer to systems42-dashboard; this also covers [[DR-026-context-diagram-captured-as-drawn|DR-026]], [[DR-032-dashboard-short-nav-and-command-k-search|DR-032]], [[DR-033-dashboard-three-areas-two-levels-hide-list|DR-033]] and [[DR-036-arc42-building-blocks-and-drivers|DR-036]].
- [[DR-031-product-export-via-allow-list-script|DR-031]]: `_system/apps/` left the product allow-list, as `new-project.sh` already does; noted as a dated amendment.
- No decision changed and no status changed; the accepted pages go through a PR.

## [2026-11-19] inspect | Deprecate the dashboard pages moved to systems42-dashboard (#38, step 1)

- systems42-dashboard PR #48 moved meta's dashboard requirements and decisions, as its DR-005 says. Gernot Starke decided page by page, with the rule "less is better".
- Deprecated, now stubs with one line pointing to the successor: [[FR-011-configure-what-the-dashboard-shows|FR-011]] (covered by FR-046 there), [[FR-012-visualise-the-requirements-hierarchy|FR-012]] (FR-047), [[FR-013-hide-cross-references-and-metadata|FR-013]] (part of FR-034 there), [[FR-034-show-delivery-status-on-the-dashboard|FR-034]] (part of FR-034 and FR-022 there), [[QR-004-current-browser-support|QR-004]] (QR-003), [[DR-022-dashboard-self-shutdown-lifecycle|DR-022]] to [[DR-033-dashboard-three-areas-two-levels-hide-list|DR-033]] (DR-006 to DR-010).
- [[FR-010-requirements-dashboard|FR-010]] and [[BB-001-dashboard|BB-001]] stay as the product-level description and no longer list the moved pages. The index marks the ten as deprecated.
- Other pages that mention the ten keep their links; the stubs lead on. `superseded-by:` stays empty, because it cannot point into another wiki before #47.

## [2026-11-19] inspect | Dashboard requirements: one home in systems42-dashboard (#49, #38 point 1)
- Source: `raw/dashboard-requirements-one-home.md`, now [[SRC-036-dashboard-requirements-one-home]] in `raw/ingested/`. The matching capture in systems42-dashboard created FR-047 to FR-053, QR-003 and DR-006 there.
- Removed (retired IDs): FR-011, FR-012, FR-013, FR-034, QR-004, DR-022, DR-023, DR-025, DR-032, DR-033. FR-010 shortened and points to systems42-dashboard by URL; BB-001 lost its `decisions:` and its assigned stories and points there too. DR-024 stays (method decision).
- Links repaired in FR-006, FR-009, FR-022, FR-029, CON-004, STK-009, DR-027, DR-039, ISS-018, ISS-019 and `proj-terminology-graph`; where a removed page was the reason, the text now names it as retired and links the dashboard successor by URL. DR-039 no longer lists DR-023 in `amends:`; it amended it before the term network moved.
- Left as they are: this log, the source records SRC-007, SRC-011, SRC-013 and SRC-014 (their `ingested-pages:` name pages that no longer exist) and the plans and specs under `docs/superpowers/`.
- The deprecated stubs that #50 made of these ten pages are removed with them.
- Accepted pages were touched, so this goes as a PR. No decision and no status changed in meta.

## [2026-10-27] implement | Implement loop review verification
- The Implement-skill references now live on the delivery branch, where the skill and workflow are installed.
- Verified on `implement-delivery-loop`: the complete dashboard script suite, metamodel lint and `test-new-project.sh` pass; `delivery.py --dry-run FR-007 FR-011` reports no drift.

## [2026-10-28] implement | Implement loop rebased onto the FR consolidation
- Rebased `implement-delivery-loop` onto `fr-type-consolidation` at `2b17aae` (PR #29 with its review fixes and the Dashboard building block). The only conflict was this log; both histories were kept.
- Restored delivery tracking by reverting `5a4c111`: the `delivery` / `delivery-checked` fields and lint checks, `implementable_levels` on the notation files, the dashboard delivery badges and filter, the Capture/Inspect/grill delivery steps, and the delivery records on [[FR-007-record-the-level-1-building-block-view|FR-007]] and [[FR-011-configure-what-the-dashboard-shows|FR-011]].
- Adapted to the consolidation: the FR template now carries only frontmatter plus a note that only Implement sets delivery; `implementable_levels` is documented in the meta-metamodel; the Implement workflow defines directly implementable levels through it; `primary-actor` stays a use-case notation field.
- Delivery note: since its 2026-10-27 check, FR-011 gained `building-blocks: [[BB-001-dashboard]]`, a source and a new `updated:` date; its story and acceptance criteria are unchanged. The restore commit becomes its new delivery baseline, so the human is asked to confirm this as a non-functional change. FR-007 is unchanged.
- Metamodel lint, all dashboard test scripts and `test-new-project.sh` pass.

## [2026-10-28] implement | Delivery checker and lint review fixes
- Acted on an external review of `implement-delivery-loop` at `47ae9ab`; all seven findings held.
- `delivery.py`: strips `delivery` / `delivery-checked` only from the frontmatter, so body text that looks like them is compared as content (FR-032); a page added with delivery fields is its own baseline; a renamed page is read under the path it had at its baseline commit. New `tests/test_delivery.py` covers all three plus outdated marking, in a throwaway Git repository; all four tests fail against the previous script.
- Lint: each notation lists its `delivery_states` (`partial` only for use case), and `delivery-checked` needs a time and a timezone. New lint tests cover both.
- `implement.md`: a use case stays `partial` while any slice of the whole use case is unbuilt (FR-031).
- [[FR-005-link-a-requirement-to-a-building-block|FR-005]], [[FR-029-implement-requirements|FR-029]] and the index no longer say the `concerns` relation is missing; FR-005 still has no delivery record.
- Metamodel lint, all dashboard test scripts (now 37) and `test-new-project.sh` pass; `delivery.py --dry-run` reports FR-007 and FR-011 clean.

## [2026-10-29] implement | Use-case delivery follows its refining stories
- The human decided (2026-10-29) that a use case refined by Agile features or stories cannot be `implemented` while a refining story is not; the reverse does not hold.
- [[FR-031-track-requirement-delivery|FR-031]] gained two acceptance criteria; `implement.md` and `inspect.md` state the rule. Lint reports a use case at `implemented` whose refining stories (also under a refining feature) are not all `implemented`, or whose refining feature has no stories. `delivery.py` lists a use case for a human recheck when a refining story is or becomes `outdated`, also in a dry run, and never changes the use case.
- New tests in `test_metamodel_lint.py` and `test_delivery.py`. Metamodel lint, all 37 dashboard test scripts and `test-new-project.sh` pass.

## [2026-10-29] implement | Delivery check review fixes
- `metamodel-lint.py` and `delivery.py` now share `_system/scripts/fr_hierarchy.py`: parent links resolve to the page stem (path-qualified links work), and deprecated stories no longer count towards a use case (maturity and delivery stay independent: an accepted story with `delivery: removed` still counts).
- A targeted `delivery.py` check of a use case includes its refining stories; a targeted check reports only use cases it selects or that a selected story refines.
- Verified: dashboard test scripts, metamodel lint and `test-new-project.sh` pass; new tests cover the four cases.

## [2026-11-21] implement | Implement loop restacked onto main
- Rebased `implement-delivery-loop` onto `main` at `4949d0a`. Its base PR, meta#29, is merged; since then the dashboard left this repository (meta#38, #49) and glossary terms became domain terms (DR-039).
- Dropped from this branch: the dashboard templates, stylesheet and app changes (delivery badges and filter), now systems42-dashboard FR-048; the FR-011 delivery recheck, since FR-011 is retired here. The specification pages FR-029 to FR-033 and DT-022 to DT-024 were already on `main` and keep their `main` version, except FR-029's backfill note, which again records FR-007 as backfilled.
- Moved: `test_delivery.py` and the delivery lint tests to `_system/scripts/tests/`, next to the other method tests.
- Metamodel lint, all four `_system/scripts/tests/` scripts and `test-new-project.sh` pass; `delivery.py --dry-run` reports FR-007 without drift.

## [2026-11-21] implement | delivery.py keeps the page layout when marking outdated
- Found in the tandem review of the restack: `write_delivery` rebuilt the closing `---` with one newline, so marking a page `outdated` deleted the blank line before its heading. It now replaces only the frontmatter body.
- New regression test `test_marking_outdated_changes_only_the_delivery_line` in `_system/scripts/tests/test_delivery.py`; it failed before the fix. Metamodel lint and all four `_system/scripts/tests/` scripts pass.
- Left open: delivery fields written with quoted keys (`"delivery": …`) are valid YAML but not found by the Git history search; a rare edge case, not fixed.

## [2026-11-21] implement | Review comments on PR #30
- Gernot Starke's review: [[FR-029-implement-requirements|FR-029]] dropped the open point about the former FR-011's test, since FR-011 is retired here and the note no longer applies to anything in meta. The successor, systems42-dashboard FR-046, does not need it.
- The `CHANGELOG.md` entry "Implement loop v1" moved from *Removed* to *Added*, where the restack should have put it.

## [2026-11-21] capture | Recover (archeology): derive requirements and architecture from existing code
- Source: `raw/derive-requirements-from-existing-implementations.md`, extended the same day with the abstraction principle, the top-down approach and the first trial on systems42-dashboard `8b98d1a`; now [[SRC-037-recover-loop-definition]] in `raw/ingested/`.
- Grilled with the human: Recover is a fifth loop that feeds Capture (named Recover, alias Archeology); its report goes to the `raw/` inbox with agent frontmatter; the human names the scope, depth defaults to level 1, one level deeper only for a named feature or block; the run ends with its own closing round whose answers go into the report; requirement IDs cited in code are resolved in the run, a repeated Inspect check stays an idea; goals GOAL-004 and GOAL-006; one feature with three stories; roles requirements engineer or architect.
- Closing round: FR-035 success metric is the share of findings accepted unchanged in the closing round (no baseline or target yet); all priorities stay Should; the trial report is not committed and serves as the benchmark for the skill's first run, then is deleted.
- Skeptical review with the human before commit: the depth story became criteria of FR-036 (it had no value on its own; its draft ID was never committed and is not reused), FR-038 was cut to what differs from Capture's closing round, ACT-005 links FR-036 instead of repeating its criteria, and FR-036 links [[DT-026-abstraction]] instead of restating its tests.
- Created: [[DT-025-recover-loop]], [[DT-026-abstraction]], [[ACT-005-recover]], [[FR-035-recover-requirements-and-architecture-from-existing-code]], [[FR-036-recover-a-scope-into-a-recovery-report]], [[FR-038-answer-recovery-gaps-in-a-closing-round]].
- Reciprocal `related:` added on DT-003, DT-004, DT-006, DT-020, DT-021, ACT-001, ACT-002, ACT-004, CON-001, FR-029, STK-002, STK-004.

## [2026-11-21] capture | arc42 template 9.1, EN, with help
- Source: [[SRC-038-arc42-template-v9-en-with-help]], archived to `raw/ingested/arc42-template-EN-withhelp-markdown/`. Captured for sections 4, 6, 7, 8 only; sections 1–3 and 9–12 are commons already, nothing duplicated ([meta issue #57](https://github.com/systems42-org/meta/issues/57)).
- Grilled and answered by the human, one question at a time: each section is a type (not a projection or an extension of activity models); prefixes SOL, RS, DN, CC; "crosscutting concept", never "concept"; a decision record.
- Created: [[DR-040-arc42-sections-4-6-7-8-as-content-types]]; types, templates and folders for `solution-strategy`, `runtime-scenario`, `deployment-node`, `crosscutting-concept`; relations `participants`, `realizes`, `hosts`, `connects`, `applies-to`; projection `deployment-diagram`.
- Updated: `fw-arc42` (A1, A3, A4, A5 now `in`), anchor `arc42`, relations `parent`, `drivers`, `shaped-by`; `AGENTS.md` type table, `capture.md` step 4, the requirements-wiki skill description; `_system/index.md`, `CHANGELOG.md`.
- `test-new-project.sh`: its made-up "new project folder" was `wiki/runtime-scenarios/`, now a real type; renamed to `wiki/risk-registers/`.
- No instance pages for meta itself yet; no Issues raised.

## [2026-11-22] capture | Review of PR #58 (arc42 sections 4, 6, 7, 8)
- Peter Gerstbach's review: the field structure now follows isaqb-atrium DR-010, which systems42-dashboard already renders. Kept from this PR: the type names (`crosscutting-concept`, not `concept`), `realizes:`, section 4.
- [[DR-040-arc42-sections-4-6-7-8-as-content-types|DR-040]] names atrium DR-010 as prior art and lists what is taken over and what is not.
- Runtime scenario: structured `steps:` replaces `participants:` and the prose steps; `trigger:` dropped (body). New relation `steps`, projection `sequence-diagram`, rule `runtime-matches-uses`.
- Deployment node: `stereotype`, `technology`, `connects: [{to, protocol?, note?}]`, `drivers`, `decisions`; `environment:` dropped (an environment is a node with that stereotype).
- Crosscutting concept: `category:`, `applies-to:` also for deployment nodes, projection `governed-by`.
- `state:` and `superseded-by:` on building blocks and all four new types; `rel-superseded-by` gains their edges.
- `proj-addressed-by` reads solution strategies, deployment nodes and crosscutting concepts too.
- `new-project.sh sync` creates missing type folders; `test-new-project.sh` covers a project from before these types.
- SRC-038 was missing from the branch (main had taken SRC-037 meanwhile); added in the merge.

## [2026-11-22] fix | acceptance-criteria anchor: quoted applies-to
- `applies-to:` held an unquoted entry with ": " inside, which YAML reads as a mapping; the dashboards (Python, Go) printed it differently. Found by systems42-dashboard's parity test during the method sync ([systems42-dashboard#109](https://github.com/systems42-org/systems42-dashboard/pull/109)).

## [2026-11-22] implement | FR-036, FR-038 Recover loop
- Built: `_system/workflows/recover.md`, the `recover` skill (`.agents/skills/recover/`, symlinked in `.claude/skills/`), the capture.md step 6 paragraph on recovery reports, the requirements-wiki skill entry, `_system/README.md`, a pointer in `docs/patterns/code-archaeology.md`, and a CHANGELOG entry.
- Requirement changes made with the human during the run: [[FR-036-recover-a-scope-into-a-recovery-report|FR-036]] names the report's scope and lists delivery candidates for an Implement backfill; [[FR-038-answer-recovery-gaps-in-a-closing-round|FR-038]] asks one gap per message, openly for intent, lists existing pages under "may apply" and keeps those links in the report; [[FR-035-recover-requirements-and-architecture-from-existing-code|FR-035]]'s success metric is new knowledge, filled wiki gaps and the human's better understanding, with nodding a warning sign, not a measure.
- Checked by a run on systems42-dashboard `8b98d1a` (report `raw/recovery-systems42-dashboard-8b98d1a.md` in that repository), compared with the hand-made trial on the same revision. FR-036: 11 of 12 criteria pass; "one level deeper for a named element, decline whole-scope depth" is not verified (no element was named). FR-038: 7 of 8 pass; "report not edited after handoff to Capture" is not verified (no handoff yet).
- Delivery set to `implemented` on both stories on the human's decision, who accepted the two unverified criteria on the workflow's text; they stay marked not verified in the PR.
- Lesson for a follow-up: the pinned revision was behind the repository's `main`, which had meanwhile synced delivery fields from meta; Recover should say when the pinned revision is behind the default branch.

## [2026-11-25] capture | Verify the delivery of stories that are already built
- Source: [[SRC-039-verify-delivery-of-already-built-stories]].
- Created: [[FR-039-verify-the-delivery-of-a-story-that-is-already-built]], a story under [[FR-029-implement-requirements|FR-029]].
- Updated: [[FR-029-implement-requirements|FR-029]] (child), [[FR-031-track-requirement-delivery|FR-031]] (verify commit as a second way to record delivery; human acceptance of `not verified` criteria), [[DT-021-implement-loop|DT-021]] (the term "verify run"), [[ACT-004-implement|ACT-004]] (exception for stories already built). [[FR-036-recover-a-scope-into-a-recovery-report|FR-036]] left unchanged: it is `implemented`, and a new `related:` link would mark it outdated.
- Grilling decisions by the human: the human selects the stories; no plan, branch or build; the human confirms the result table in the conversation and the agent commits to `main`, with the table in the commit message; a failed criterion means no delivery and a question to the human; features without stories are reported, not given stories; Capture of a recovery report offers a verify run and never starts one; the term is "verify run".
- Closing round: all four questions answered, no Issues raised. Verify runs also recheck `outdated` stories; a code review counts as evidence when it names the place that meets the criterion; `not verified` criteria (for example hard to measure ones) allow delivery only on the human's explicit acceptance, as on 2026-11-22 for FR-036 and FR-038.
- Parked: the workflow changes (implement.md and skill, capture.md, recover.md "backfill run") need their own PR; noted on FR-039.

## [2026-11-25] implement | FR-039 Verify the delivery of a story that is already built
- Built: the verify run in `_system/workflows/implement.md` and the `implement` skill. The normal loop gains human acceptance of `not verified` criteria (FR-031) and the code-review evidence rule. `capture.md` offers a verify run for a recovery report's delivery candidates, and `recover.md` says "verify run" instead of "backfill run". A CHANGELOG entry.
- Requirement change made with the human during the run: [[FR-039-verify-the-delivery-of-a-story-that-is-already-built|FR-039]] now puts the log entry in the verify commit, since an entry cannot name the commit it is part of and a run keeps one commit.
- Checked by review of the workflow text: all 9 criteria pass. No real verify run has been done yet.
- Codex review: readiness check, delivery fields kept on a failed or declined recheck, recheck before commit when `main` moved, one log entry per run, one rule for `not verified` in step 6, use-case slices in the normal loop. The commit-policy finding was not taken: `_system/log.md` is a maintained file that captures already commit to `main`. Criteria 7 and 8 changed with the human, so FR-039 was rechecked: 9 of 9 pass against `2164a0f`, confirmed by the human.

## [2026-11-25] implement | verify run: FR-036
- [[FR-036-recover-a-scope-into-a-recovery-report|FR-036]]: implemented, 12 of 12 criteria pass by code review of `_system/workflows/recover.md`, checked against `2164a0f`. Recheck of an `outdated` story after criterion 11 was reworded ("verify run" instead of "Implement backfill"). The human confirmed the table. Criterion 3 passes on the workflow text. The behaviour itself was not observed.
- First real verify run. Deviation: committed to the branch of FR-039's PR, not to `main`, since the workflow is not merged yet.

## [2026-11-25] implement | FR-036 Recover a scope into a recovery report
- New criterion, agreed with the human: Recover compares the pinned revision with the default branch before reading the code, asks whether to update when it is behind, and records the result or "not compared" in the report. Follow-up from [meta#59](https://github.com/systems42-org/meta/issues/59) and the lesson of 2026-11-22.
- Built: step 3 and the report skeleton in `_system/workflows/recover.md`, step 1 of the `recover` skill, a CHANGELOG entry.
- Commands checked on systems42-dashboard: `8b98d1a` is 197 commits behind `origin/main` (`e757c5d`), 161 of them touch the repository. `origin/HEAD` was not set on that clone, so the workflow names `git ls-remote --symref origin HEAD` as the fallback.
- 13 of 13 criteria pass against `5e735a7`, confirmed by the human. The question to the human was not observed in a real Recover run.
- Codex review: the git commands were dropped from step 3. It now states the intent, since prescribed commands miss cases such as single-branch clones. After an update, the agent pins the new revision and keeps the old one for the report. FR-036's wording is unchanged.
- Second Codex review: FR-036's new criterion now asks only when the revision is behind, matching the human's answer to question 1. Step 3 again says to wait for the answer before reading the code. Recheck: 13 of 13 criteria pass against `b358eb7`, confirmed by the human.

## [2026-11-26] capture | The systems42 logo, its files and rules
- Source: [[SRC-040-systems42-logo]], the helix logo files (4 SVG, 18 PNG, light and dark, favicon) with a rules note in German by Peter Gerstbach, in `raw/ingested/systems42-logo/`. Only the released variant; nothing from the logo's private working repository beyond these files. `sha256` in the record is that of `README.md`; over all files (sorted `shasum` list, hashed): `707128c2b04144359f57399c736eefee4f558fbb20dcb194b453a211c3781f23`. The note still names the inbox path `raw/systems42-logo/`; left unchanged, `raw/` is human-owned.
- Created: [[CON-006-the-systems42-logo]] (organizational), [[QR-005-the-brand-is-legible]] (usability, must, testable), [[ISS-021-final-wordmark]].
- Grilling decisions by the human: the brand holds for every appearance of Systems42 without exception, including the dashboard, whose maintainer made the helix its shipped brand the same day (systems42-dashboard#225); the canonical files are those in `raw/`, every other copy is byte-identical; one QR with three measures (text 4.5:1, logo strands 3:1, favicon strands 3:1 on light and dark tab bars), must; the wordmark is provisional and its final form an Issue.
- Closing round: one question, answered. [[DR-024-graphical-brand-requirements|DR-024]]'s section "Project identity today" is out of date (per-wiki brands exist since the dashboard's FR-031); it is left unchanged here and goes to its own PR, as is DR-024's link to CON-006.
- Parked: that DR-024 PR. Not yet captured: `raw/color-discussion/` (green = requirements, blue = architecture), in the inbox since 2026-10-12.

## [2026-11-28] harvest | Shop Example Cockburn capture

- Applied `meta-cockburn-harvest-7c6f25e.patch` from the [Shop Example method revision](https://github.com/systems42-org/shop-example/commit/7c6f25e) to the [[notation-use-case|Cockburn notation]] and the [[_system/workflows/capture|Capture workflow]].
- Aligned the acceptance criteria in [[FR-024-write-requirements-as-cockburn-style-use-cases|FR-024]]. The [Shop Example MVP capture](https://github.com/systems42-org/shop-example/commit/3c55330179396227723cf231b073f431a224386d) produced one Kite and three linked Sea drafts.

## [2026-11-28] implement | verify run: FR-024

- Selected by the human: [[FR-024-write-requirements-as-cockburn-style-use-cases|FR-024]]. Checked against commit `7f7d05a` (after meta#74 changed its criteria). Outcome: `implemented`, all six criteria pass; the human confirmed the result table.
- Evidence: `notation-use-case.md` (Capture guidance, template blocks), `capture.md` (linking recorded answers), `inspect.md` (minimal guarantee check), and the [Shop Example MVP capture](https://github.com/systems42-org/shop-example/commit/3c55330179396227723cf231b073f431a224386d) with one Kite and three linked Sea use cases.
- Not exercised in practice: deriving acceptance tests from a use case (criterion 4), an Inspect run flagging a missing minimal guarantee (criterion 5), and an Issue for an unanswered closing-round question (criterion 3).

## [2026-11-30] issue | Rename the Clarify loop to Resolve?
- Linked "clarify" at the end of [[DT-004-inspect|DT-004]]'s definition to [[DT-020-resolve|DT-020]] (`f481699`).
- Raised [[ISS-022-rename-the-clarify-loop-to-resolve|ISS-022]] at the human's request: "Clarify" does not set the loop apart from Inspect. Options: rename to Resolve, or keep Clarify. Mirrored as [meta#75](https://github.com/systems42-org/meta/issues/75) with the migration plan; nobody runs the loop yet.
- Found while planning: [[DT-020-resolve|DT-020]] says there is no `_system/workflows/clarify.md` yet, but that workflow exists. Left for the rename, listed in meta#75.

## [2026-12-01] resolve | Should the Clarify loop be renamed to Resolve?
- Decision: option 1, taken by the team in Munich on 2026-11-30 ([meta#75](https://github.com/systems42-org/meta/issues/75#issuecomment-7286026033)). [[ISS-022-rename-the-clarify-loop-to-resolve|ISS-022]] resolved.
- Renamed, IDs unchanged, old file names and titles kept as aliases: [[DT-020-resolve|DT-020]], [[ACT-003-resolve|ACT-003]], [[FR-028-resolve-open-issues-with-the-ai|FR-028]]. DT-020 now says the loop ends in `resolved` or `wontfix` and names its workflow, which already existed.
- Links and loop names updated in [[DT-003-capture|DT-003]], [[DT-004-inspect|DT-004]], [[DT-021-implement-loop|DT-021]], [[DT-025-recover-loop|DT-025]], [[ACT-001-capture|ACT-001]], [[ACT-002-inspect|ACT-002]], [[ACT-004-implement|ACT-004]], [[FR-029-implement-requirements|FR-029]], [[FR-030-approve-and-build-a-requirement-slice|FR-030]], [[FR-033-warn-on-changes-to-delivered-requirements|FR-033]], [[FR-039-verify-the-delivery-of-a-story-that-is-already-built|FR-039]]. [[ISS-008-clarify-loop-is-referenced-but-undefined|ISS-008]]: links only, text unchanged as history. SRC-010, SRC-013 and two earlier log lines: link targets only.
- Delivery warning: [[FR-039-verify-the-delivery-of-a-story-that-is-already-built|FR-039]] has delivery `implemented`; the change replaces one link (Clarify → Resolve) in an acceptance criterion. The human decides whether the meaning is unchanged.
- Machinery (by PR): `workflows/clarify.md` → `resolve.md` plus a one-release stub under the old name; `capture.md`, `inspect.md`, `implement.md`, `_system/README.md`, `requirements-wiki` skill, `CHANGELOG.md`.
- Downstream issues opened for the dashboard and the website.

## [2026-12-01] implement | verify run: FR-039
- Selected by the human: [[FR-039-verify-the-delivery-of-a-story-that-is-already-built|FR-039]], a recheck after [meta#112](https://github.com/systems42-org/meta/pull/112) renamed Clarify to Resolve in one of its criteria. The human confirmed that the meaning is unchanged.
- The deliverables changed in five commits since the last check (2026-11-25), so every criterion was checked again against `768b09c`. Outcome: `implemented`, all nine criteria pass; the human confirmed the result table.
- Evidence: `implement.md` (verify run steps 1–6, main loop step 5, delivery fields, stop conditions), the `implement` skill, `capture.md` (offering a verify run after a recovery report) and `recover.md` (delivery candidates).

## [2026-12-01] resolve | req42 blocks 09 and 10: resources and teams in R4
- Grilled with the human after the renumbering ([meta#114](https://github.com/systems42-org/meta/issues/114)). Decisions: teams are resources, next to budget, time and infrastructure. The type is `resource`, not `asset`. Five fields: `kind`, `amount`, `unit`, `available`, `members`. A fixed deadline is a resource, not a constraint. Roadmap elements link resources with `uses:`. No decision record: the human chose the issue text as the record.
- [[ISS-004-term-asset-is-ambiguous|ISS-004]] and [[ISS-005-req42-assets-and-teams-excluded-without-rationale|ISS-005]] set to `in-progress` with the decision. They resolve when [meta#100](https://github.com/systems42-org/meta/issues/100) is applied.
- GitHub: [meta#100](https://github.com/systems42-org/meta/issues/100) and [meta#104](https://github.com/systems42-org/meta/issues/104) updated, [meta#103](https://github.com/systems42-org/meta/issues/103) closed in favour of #100, [meta#107](https://github.com/systems42-org/meta/issues/107) adjusted.
