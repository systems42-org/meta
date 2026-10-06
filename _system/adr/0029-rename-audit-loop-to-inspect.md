# ADR-0029: Rename the audit loop to inspect

- **Status:** accepted
- **Date:** 2026-10-06
- **Related:** [[0005-ubiquitous-language-english|ADR-0005]],
  [[0028-rename-ingest-loop-to-capture|ADR-0028]]

## Context
Systems42 names its second loop **Inspect** (source
[[raw/sources/SRC-002-inspect-loop-definition]], captured as [[GLO-002-inspect]] and
[[ACT-002-inspect]]). This vault is itself a Systems42 instance, and its
health-check procedure was called **audit**. ADR-0028 renamed the first loop
(ingest → capture) for exactly this reason and explicitly left the audit rename to
"its own capture and its own ADR". That capture has now happened.

The word "audit" also appears in **code**: the maintenance script
`_system/scripts/concept-cluster-audit.py` that implements two tiers of the
relationship check.

## Decision
We rename the **operation**: `_system/workflows/audit.md` becomes
`_system/workflows/inspect.md`, the log prefix becomes `inspect |`, the sibling
workflow `relations.md` is retitled "Relationship inspection", and the schema layer
(`CLAUDE.md`, `_system/README.md`, the vendored skills, `docs/GETTING-STARTED.md`)
says "inspect" wherever it means the loop. The workflow gains the same
"loop in one breath" header as `capture.md`, tying its check list to the loop's
step 1 and its output to step 2.

We **keep the script name unchanged**: `concept-cluster-audit.py` is code with its
own tests and callers; renaming it is a separate, mechanical change, deferred for
the same reason ADR-0028 deferred the storage vocabulary.

The source says *all* findings go to humans. The wiki's instance keeps auto-fixing
high-confidence mechanical findings (exact-match broken links). This deviation is
**not** decided here; it is put to the human as an open question (log entry of
this capture).

The `/capture` slash command (`.claude/skills/capture/SKILL.md`) was added in the
same session as a thin entry point to `capture.md`; it carries no procedure of its
own. An `/inspect` counterpart is the obvious next step but is not part of this
decision.

## Consequences
All three loop names the product defines — Capture, Inspect, Clarify — are now
either the vault's own operation names or (Clarify) an open Issue
([[ISS-001-clarify-loop-is-referenced-but-undefined]]). Readers of older material
meet "audit" and must know it means inspect (this ADR is the pointer). The script
name is mildly inconsistent with the operation name until the follow-up change.
