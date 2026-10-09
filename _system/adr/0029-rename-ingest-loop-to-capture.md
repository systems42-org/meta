# ADR-0029: Rename the ingest loop to capture

- **Status:** accepted
- **Date:** 2026-10-06
- **Related:** [[0005-ubiquitous-language-english|ADR-0005]],
  [[0006-provenance-records-location|ADR-0006]],
  [[0008-raw-inbox-ingested-archive|ADR-0008]]

## Context
Systems42 names its own loops **Capture**, **Inspect** and **Clarify**
(source [[raw/sources/SRC-005-capture-loop-definition]]; the Inspect definition is
still in the inbox). This vault is itself a Systems42 instance, and its agent
workflow for "source → typed pages" was called **ingest**. Two names for one loop
violate the vault's own ubiquitous-language rule (ADR-0005), and the first
glossary term of the product ([[GLO-003-capture]]) would have contradicted the
name of the procedure that created it.

The word "ingest" is, however, also baked into **storage vocabulary**: the archive
folder `raw/ingested/` (ADR-0008), the source template's `status: ingested` and
`ingested-pages:` fields (ADR-0006), and the dashboard code and tests that read them.

## Decision
We rename the **operation**: `_system/workflows/ingest.md` becomes
`_system/workflows/capture.md`, the log prefix becomes `capture |`, and the
schema layer (`CLAUDE.md`, the other workflows, the two vendored skills,
`docs/GETTING-STARTED.md`) says "capture" wherever it means the loop. The
workflow gains an explicit step for the loop's first move, *normalise the input to
clean markdown*, which the old procedure assumed silently.

We **keep the storage vocabulary unchanged for now**: `raw/ingested/`,
`status: ingested`, `ingested-pages:`. Renaming those is a separate decision
that touches code and tests; it is put to the human as an open question, not
decided here.

Historical ADRs and the design notes under `docs/superpowers/` are not rewritten;
they describe the vault as it was.

## Consequences
The procedure and the product's first glossary term now use one word. Readers of
older ADRs meet "ingest" and must know it means capture (this ADR is the pointer).
The storage names are now mildly inconsistent with the operation name until the
follow-up decision lands. The audit loop is **not** renamed here, although an
"inspect" source already sits in the inbox; that is its own capture and its own ADR.
