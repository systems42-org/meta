# Log

Append-only. One entry per operation. Keep the prefix exact so the log is
greppable: `grep '^## \[' _system/log.md | tail -5`.

<!-- Format (indented so the grep above does not match it):
    ## [YYYY-MM-DD] <op> | <subject>
    - Source / scope, grill gate, created, updated, issues, open questions
-->

## [2026-10-06] capture | Capture — the new name for the former ingest loop
- Source: SRC-001 (raw/ingested/capture - the new name for the former ingest loop.md)
- Grill gate: run against an empty wiki; no glossary conflicts possible. "Spec chapters" read as req42 blocks (unconfirmed). Clarify referenced but undefined.
- Created: GLO-001-capture, ACT-001-capture, ISS-001-clarify-loop-is-referenced-but-undefined
- ADR: 0028-rename-ingest-loop-to-capture — workflow ingest.md → capture.md, log prefix now `capture |`; storage vocabulary (raw/ingested/, ingested-pages:, status: ingested) unchanged pending decision
- Schema touched: CLAUDE.md, _system/index.md, _system/README.md, workflows/{capture,bootstrap,audit,relations}.md, .claude/skills/{grill-requirements,requirements-wiki}/SKILL.md, docs/GETTING-STARTED.md
- Open questions put to the human (not yet Issues): spec chapters = req42 blocks?; where do normalised markdown copies live?; rename storage vocabulary too?; which stakeholders may trigger Capture?
- Not touched: "inspect" source still in the inbox (audit loop rename is a separate capture)

## [2026-10-06] capture | Inspect — the new name for the former audit loop
- Source: SRC-002 (raw/ingested/inspect - the new name for the former audit loop.md)
- Grill gate: run against GLO-001/ACT-001/ISS-001. Findings: "after capture" is an event trigger, not time-triggered; "certified intervals" read as *certain intervals*; "rules/guardrails/constraints" collides with the Constraint content type (→ ISS-002); author's own "(backlog?)" left open; source says *all* findings go to humans while inspect.md auto-fixes mechanical ones (deviation noted, not decided).
- Created: GLO-002-inspect, ACT-002-inspect, ISS-002-inspect-vocabulary-collides-with-constraint-type
- Updated: GLO-001-capture (links Inspect), ACT-001-capture (related), ISS-001 (second source, Inspect pages, Clarify source now in inbox)
- ADR: 0029-rename-audit-loop-to-inspect — workflow audit.md → inspect.md, log prefix now `inspect |`, relations.md retitled; `concept-cluster-audit.py` unchanged pending decision
- Schema touched: CLAUDE.md, _system/README.md, _system/index.md, workflows/{inspect,relations,capture}.md, .claude/skills/{requirements-wiki,capture}/SKILL.md, docs/GETTING-STARTED.md
- New: `/capture` slash command at .claude/skills/capture/SKILL.md (entry point to capture.md; no procedure of its own)
- `grilling` skill not among available skills — questions put to the human in chat instead
- Open questions put to the human (not yet Issues): is the list of Issues a "backlog" (collides with req42 Product Backlog; recommend no)?; may the wiki's Inspect auto-fix mechanical findings (recommend yes)?; canonical word for check rules — "guardrail"? (ISS-002); still open from SRC-001: spec chapters = req42 blocks?, normalised-markdown location, storage-vocabulary rename, which stakeholders trigger the loops?; add an `/inspect` skill mirroring `/capture`?
- Not touched: "Clarify - the third loop.md" still in the inbox (next capture; should resolve ISS-001)
