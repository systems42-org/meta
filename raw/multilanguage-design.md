# Multilanguage support for the x42 frameworks — design proposal

Status: draft proposal for [meta#65](https://github.com/systems42-org/meta/issues/65).
Not yet decided; replaces options A–C of that issue with an option D.

## Problem

A wiki's language is a per-project constraint (AGENTS.md, *Language*; bootstrap
step 2 records it as a `CON-NNN` and edits the *Language* convention in
`AGENTS.md`). The product does not follow it: every `make new` wiki ships German
text (`docs/req42/req42-framework-DE.md`, German section names in
`docs/req42/README.md`, `label_de` on 17 type pages and `title_de` on framework
blocks in `_system/metamodel/`, shown on the dashboard's `/metamodel` page). The
new isaqb-atrium is to be English-only.

At the same time German is **not** a dead language for Systems42: the founders
have a large DACH audience, many DACH organisations use German as their
ubiquitous language, and arc42 and req42 have carefully chosen official
translations. Long term the product should support several languages.

## Design principle

**Agent context grows with the project's language, not with the number of
supported languages.** Files on disk cost nothing; only files an agent reads
cost context. Adding a language must not enlarge any file an agent routinely
reads.

The current inline `label_de` pattern breaks this principle: a `label_fr`
would be added to every type page and read by every agent that opens one.

## Proposal (option D)

1. **The project language is one setting: `language:` in `_system/wiki.yaml`**
   (ISO 639-1 code). It is the single source every consumer defers to.
   - `new-project.sh` writes it explicitly (`language: en` unless told
     otherwise); bootstrap step 2 sets it alongside the `CON-NNN`.
   - There is **no silent default** for existing wikis. A wiki whose
     `wiki.yaml` lacks the field keeps working as today until it is set: `sync`
     stops with a message asking the human to add it (pointing at the
     project's language Constraint), and agents that find it missing ask
     instead of assuming English. This protects wikis whose bootstrap recorded
     a non-English language only in `AGENTS.md`, which `sync` overwrites.
2. **All language instructions defer to that setting.** The *Language*
   convention in `AGENTS.md`, `_system/workflows/capture.md`,
   `_system/workflows/bootstrap.md` (which no longer edits `AGENTS.md`), and
   the skills that restate the rule (`grill-requirements`, `requirements-wiki`)
   say "captured in the project language (`wiki.yaml` → `language`)" instead
   of "in English". One constant sentence each, independent of the number of
   languages.
3. **The metamodel stays monolingual.** Type and framework pages carry only
   English ids and labels; `label_de` and `title_de` are removed, and
   `meta-metamodel.md` drops them from its schema tables.
4. **One translation catalog per language: `_system/i18n/<lang>.yaml`.** It maps
   **stable keys** to translated strings:
   - type labels, keyed by type `name` (`type.goal: Ziel`),
   - framework block titles, keyed by block id (`block.R1: Visionen und Ziele`),
   - template and notation body sections, keyed by **section ids scoped to the
     template** (`template.goal.vision`), never by heading text. Templates
     (`_templates/`) and notation skeletons (`_system/metamodel/notations/`)
     mark each section with its id, e.g. `## Vision <!-- s:vision -->`, so the
     authoring guidance in a heading can change without orphaning a
     translation.
   English needs no catalog: the English text lives in the metamodel,
   templates and notations themselves. A new language is one new file; no
   existing file grows.
5. **Agents read only their project's catalog, and only when writing.** With
   `language: en` they read none.
6. **The dashboard selects by `language`.** It reads `wiki.yaml` → `language`,
   loads that one catalog, and falls back to the English source string per
   missing key. It is code, not an LLM, so loading catalogs costs no context.
7. **Framework texts move to `docs/<framework>/<lang>/`**, with the **same
   filename in every language**: `docs/req42/en/README.md`,
   `docs/req42/de/README.md`, `docs/req42/de/framework.md`, later
   `docs/arc42/<lang>/`. All languages ship (disk only). The lookup is **per
   file**: an agent wanting `docs/req42/<file>` reads
   `docs/req42/<language>/<file>` if it exists, else `docs/req42/en/<file>`.
   A file that exists only in another language (today: the German req42
   framework text, `de/framework.md`, with no English counterpart) is a
   source text, not a reference for that project: each language's `README.md`
   lists the files it has, and an agent mentions a source text in another
   language only when the human asks for it. Lint lists, per language, which
   reference files have no translation. The
   pointers that name the folder today — `AGENTS.md` ("fuller reference") and
   the `[[req42]]` anchor (`_system/anchors/req42.md`, "Fuller reading copy")
   — state that lookup instead of a bare directory.
8. **One template set.** Per-language template copies are rejected because
   maintenance multiplies with every language; section ids plus catalogs carry
   the translation.
9. **`metamodel-lint.py` checks every catalog** for missing and orphaned keys
   against type names, block ids and the section ids in templates and
   notations, so a third or fourth language stays maintainable.
10. **Agent machinery stays English:** AGENTS.md, workflows, skills, anchors.
    Agents already converse in any language; translating machinery would not
    cost context but would multiply maintenance.

## Rollout

The pieces must land so that no synced wiki ever has neither inline labels nor
catalogs, and no dashboard reads a format it does not know.

1. **Dashboard release N** reads `language` and `_system/i18n/<lang>.yaml`, and
   still accepts inline `label_de`/`title_de` as a fallback. Harmless for
   wikis that have neither.
2. **Product change** (one PR, amends DR-031 and DR-035):
   - adds `_system/i18n` to `PRODUCT_DIRS_MIRROR` in `new-project.sh` and to
     `test-new-project.sh`,
   - moves the inline translations into `_system/i18n/de.yaml` and removes them
     from the metamodel pages,
   - adds section ids to templates and notations,
   - adds `language:` to the generated `wiki.yaml`,
   - sets the product's `dashboard_version` to ≥ N. Pins are kept on sync, so
     `sync` **stops before changing anything** when the project's pinned
     `dashboard_version` is older than N, and tells the human to raise the pin
     first; a warning is not enough, because the pinned dashboard could not
     read the catalogs that replace the removed inline labels.
3. **Docs move** (`docs/req42/<lang>/`). `docs` is a merge directory, so `sync`
   never deletes the old paths. The product gains a short **retired paths**
   list. A retired file is a **planned deletion** and goes through the same
   sync preflight as every other deletion (dirty, staged, ignored and
   untracked files block it); on top of that it is removed only when it is
   byte-identical to the last shipped version, and `sync` reports any it kept
   because the project changed it. Wiki pages that link an old path (in meta:
   ISS-004, ISS-005, ISS-019) are updated in the same change; `sync` lists such
   links in derived wikis for the human, it does not rewrite project pages.
   The export and dirty-file fixtures in `test-new-project.sh` move to the new
   paths, and a separate test covers retired-file cleanup (removed when
   unchanged, kept and reported when changed, blocked when dirty).
4. **The inline fallback stays in the dashboard.** `./dashboard.sh update`
   pins the latest release without checking whether the wiki has migrated, so
   an unsynced German wiki could otherwise jump to a release that ignores its
   inline labels. Keeping the fallback costs dashboard code, not agent
   context; it can be dropped only once `dashboard.sh update` refuses a
   release the wiki's format does not satisfy.

## Scope of "English-only"

After the rollout an English project's dashboard and its agent-read files
contain no German. German exists only in files that are explicitly labelled
by language: `_system/i18n/de.yaml` and `docs/*/de/`. These ship but are never
read in an English project. Quoted original-language terms in framework docs
(e.g. "Ziele sind Anforderungen") are citations, not product language; they
stay quoted with an English gloss.

isaqb-atrium's immediate need is met by rollout steps 1–2; step 3 removes the
last unlabelled German file from its `docs/`.

## Consequences

- Metamodel change (DR-035) and export change (DR-031) → PR plus a decision
  record or amendments.
- One dashboard release, with a permanent read path for the old inline format.
- Every template and notation gets section-id comments; authors must keep ids
  stable when they reword headings (lint catches orphans).
