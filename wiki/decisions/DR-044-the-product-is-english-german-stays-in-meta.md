---
id: DR-044
type: decision-record
title: The product is English, German stays in meta
status: draft
created: 2026-12-02
updated: 2026-12-02
sources: []
related: ["[[CON-005-ubiquitous-language-is-english]]", "[[QR-009-translatable]]", "[[QR-010-small-agent-context]]", "[[DR-035-explicit-metamodel]]", "[[DR-031-product-export-via-allow-list-script]]"]
tags: [decision-record]
aliases: []
kind: architecture
decided: 2026-12-02
decision-makers: [Gernot Starke]
consulted: [Peter Gerstbach]
informed: []
drivers: ["[[CON-005-ubiquitous-language-is-english]]", "[[QR-009-translatable]]", "[[QR-010-small-agent-context]]"]
amends: []
superseded-by: []
---

# The product is English, German stays in meta

> follows [[MADR]]

## Context and Problem Statement

A wiki's language is a per-project choice ([[CON-005-ubiquitous-language-is-english|CON-005]]),
but every wiki that `new-project.sh new` or `sync` writes contained German:
the German req42 template `docs/req42/req42-framework-DE.md`, German section
names in `docs/req42/README.md` and the `req42` anchor, `label_de` on the type
pages and `title_de` on the framework blocks. The dashboard's metamodel page
shows the last two. isaqb-atrium is English-only, and each sync brought the
German back ([meta#65](https://github.com/systems42-org/meta/issues/65),
[atrium#6](https://github.com/isaqb-org/atrium/issues/6), decision D4).

Which language does the product speak, and where does German live?

## Considered Options

1. **A. English product.** German stays in meta: the German template is not
   shipped, `label_de` and `title_de` are removed.
2. **B. Bilingual product, as before.** An English project removes the German
   by hand after every sync.
3. **C. The project's language decides what ships.** `new` and `sync` read the
   language from `_system/wiki.yaml` and leave out the other language's docs
   and labels.
4. **D. Multilingual product.** One label catalog per language
   (`_system/i18n/<lang>.yaml`), docs in `docs/req42/<lang>/`, a `language:`
   setting the dashboard reads (proposed on meta#65, draft in
   `raw/multilanguage-design.md`).

## Decision Outcome

Chosen option: **A, English product**, because it is the smallest change that
stops every sync from undoing an English project's cleanup, and no project
captures in German today.

### Consequences

- Good: a new or synced wiki contains no German product text.
- Good: type and framework pages lose a field that every agent read and no
  English project used ([[QR-010-small-agent-context|QR-010]]).
- Good: the product stays translatable ([[QR-009-translatable|QR-009]]). A
  later language adds files, as option D describes, instead of a field per
  language on every page.
- Bad: the dashboard shows no German labels. It needs a release that accepts
  metamodel 0.5.
- Bad: a German-speaking team has no German method text until a translation
  ships. The German template stays in meta.
- Neutral: a project's own content may still carry other languages in
  `translations:`.

### Confirmation

`test-new-project.sh` checks that neither `new` nor `sync` ships
`req42-framework-DE.md`. `meta-metamodel.md` no longer declares `label_de` or
`title_de`. `metamodel-lint.py` does not check the keys of type pages and
framework blocks, so a review catches a German label that comes back.

## Pros and Cons of the Options

- **A.** Good: small, done in one PR. Bad: drops the German labels the
  dashboard showed.
- **B.** Good: no change. Bad: every sync breaks an English project again.
- **C.** Good: each project gets its language. Bad: `new`, `sync` and the
  dashboard need language logic for a second language nobody captures in.
- **D.** Good: German and later languages ship without growing an agent's
  context. Bad: the largest change (catalogs, lint, dashboard, docs move,
  template split), and it changes [[DR-035-explicit-metamodel|DR-035]] and
  [[DR-031-product-export-via-allow-list-script|DR-031]].

## More Information

Metamodel version 0.5 records the removed fields. Option D stays open as the
way to add a language later. It would then supersede this record.
