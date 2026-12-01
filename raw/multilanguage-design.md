# Multilanguage support for the x42 frameworks — design proposal

Status: draft proposal for [meta#65](https://github.com/systems42-org/meta/issues/65)
(product language) and [meta#77](https://github.com/systems42-org/meta/issues/77)
(types and templates). Gernot approved the multilanguage direction on #65
(2026-12-01); the template split below was proposed on #77 the same day and is
not yet agreed.

## Problem

A wiki's language is a per-project constraint (AGENTS.md, *Language*; bootstrap
step 2 records it as a `CON-NNN` and edits the *Language* convention in
`AGENTS.md`). The product does not follow it: every `make new` wiki ships German
text (`docs/req42/req42-framework-DE.md`, German section names in
`docs/req42/README.md`, `label_de` on the type pages and `title_de` on framework
blocks in `_system/metamodel/`, shown on the dashboard's `/metamodel` page). The
new isaqb-atrium is to be English-only.

At the same time German is **not** a dead language for Systems42: the founders
have a large DACH audience, many DACH organisations use German as their
ubiquitous language, and arc42 and req42 have carefully chosen official
translations. Long term the product should support several languages.

## Design principles

1. **Agent context grows with the project's language, not with the number of
   supported languages.** Files on disk cost nothing; only files an agent reads
   cost context. Adding a language adds files; it never enlarges a file an
   agent routinely reads. The current inline `label_de` breaks this: a
   `label_fr` would be added to every type page and read by every agent that
   opens one.
2. **Easy for maintainers.** Adding a language means copying the English files
   and translating them. No keys to invent, no markup to learn; the lint says
   what is missing or out of step.
3. **What lands on a page is content language; everything else is machinery.**
   Machinery (AGENTS.md, workflows, skills, anchors, the metamodel, authoring
   guidance) stays English. Agents already converse in any language.

## Proposal

### Project language

1. **One setting: `language:` in `_system/wiki.yaml`** (ISO 639-1 code). Every
   consumer defers to it.
   - `new-project.sh` writes it explicitly (`language: en` unless told
     otherwise); bootstrap step 2 sets it alongside the `CON-NNN`.
   - **No silent default** for existing wikis. A wiki whose `wiki.yaml` lacks
     the field keeps working as today until it is set: `sync` stops with a
     message asking the human to add it (pointing at the project's language
     Constraint), and agents that find it missing ask instead of assuming
     English. This protects wikis whose bootstrap recorded a non-English
     language only in `AGENTS.md`, which `sync` overwrites.
2. **All language instructions defer to that setting.** The *Language*
   convention in `AGENTS.md`, `_system/workflows/capture.md`,
   `_system/workflows/bootstrap.md` (which no longer edits `AGENTS.md`), and the
   skills that restate the rule (`grill-requirements`, `requirements-wiki`) say
   "captured in the project language (`wiki.yaml` → `language`)" instead of "in
   English". One constant sentence each.

### Type pages and templates (#77)

3. **Type page and template stay separate files, with separate jobs.**
   - The **type page** (`_system/metamodel/types/type-<name>.md`) says what a
     type is: fields, rules, stereotypes, and **all authoring guidance**. The
     guidance that today sits in template comments, and in some headings (the
     goal template's Vision heading), moves here, into the body or a field's
     `doc:`. English only.
   - The **template** holds only what ends up on the page: the frontmatter
     skeleton, headings, placeholder text, and the language-neutral stereotype
     markers proposed on #77 (`<!-- stereotypes: vision -->`). No guidance, no
     meta information.
4. **Templates live in one folder per language: `_system/templates/<lang>/<type>.md`.**
   `_templates/` moves under `_system/` (the original question of #77). An
   agent reads the template at `_system/templates/<language>/<type>.md`, else
   the English one. A new language is a copy of `templates/en/`, translated.
5. **Notations get the same split.** A notation page
   (`_system/metamodel/notations/notation-<name>.md`) keeps rules and guidance;
   its page skeleton becomes a template per language next to the type
   templates. Projects' own notations (`_system/notations/`) follow the same
   rule.
6. **Frontmatter keys stay English in every language copy.** They are keys,
   not content. The lint checks they are identical to the English template and
   to the type page's `fields:`. Deriving the frontmatter from `fields:`, so
   templates hold only the body, is a possible later step, not part of this
   proposal.

### Labels for the dashboard

7. **The metamodel stays monolingual.** Type and framework pages carry only
   English ids and labels; `label_de` and `title_de` are removed, and
   `meta-metamodel.md` drops them from its schema tables. The framework
   **structure** (blocks, numbers, titles, mapping to types) stays in the
   metamodel's framework pages.
8. **One small label catalog per language: `_system/i18n/<lang>.yaml`.** It
   holds only short labels: type labels keyed by type `name` (`type.goal:
   Ziel`) and framework block titles keyed by block id (`block.R1: Visionen und
   Ziele`). English needs no catalog; the English labels are in the metamodel.
9. **The dashboard selects by `language`.** It reads `wiki.yaml` → `language`,
   loads that one catalog, and falls back to English per missing key. It is
   code, not an LLM, so it costs no context. Agents rarely need the catalog;
   when they write in the project language they read the translated template
   instead.

### Framework reading copies

10. **The metamodel points to the reading copy.** A framework page gets a field
    such as `reference: docs/req42`, so the way from a framework to its fuller
    text is in one machine-readable place. `AGENTS.md` and the `[[req42]]`
    anchor no longer repeat the path in prose. The reading copy stays under
    `docs/`: it is long explanatory text (and a CC BY-SA adaptation), not
    schema, and no agent reads it routinely; the condensed, citable version is
    the `[[req42]]` anchor.
11. **Reading copies live in one folder per language**, with the **same
    filename in every language**: `docs/req42/en/README.md`,
    `docs/req42/de/README.md`, `docs/req42/de/framework.md`, later
    `docs/arc42/<lang>/`. All languages ship (disk only). The lookup is **per
    file**: `<reference>/<language>/<file>` if it exists, else
    `<reference>/en/<file>`. A file that exists only in another language
    (today: the German req42 framework text, with no English counterpart) is a
    source text, not a reference for that project: each language's
    `README.md` lists the files it has, and an agent mentions a source text in
    another language only when the human asks for it.

### Lint

12. **`metamodel-lint.py` checks every translation against its English
    original:**
    - templates: same frontmatter keys, same headings in the same order, same
      stereotype markers (structural, by position; no section ids needed);
    - label catalogs: no missing and no orphaned keys against type names and
      block ids;
    - reading copies: lists, per language, which files have no translation.
    When an English template changes, the lint names every translation that
    has to follow.

## Delivery

Designed together, delivered as **two stacked PRs**, with **one decision
record** ("Templates split from type pages, one copy per language") that
amends DR-035 (explicit metamodel) and DR-031 (export via allow-list).

**PR 1 — restructure (#77), English only:**
- guidance moves from templates into type and notation pages; templates
  become bare skeletons with stereotype markers;
- `_templates/` → `_system/templates/en/`, added to `PRODUCT_DIRS_MIRROR` in
  `new-project.sh` and to `test-new-project.sh`; every reference to
  `_templates/` (workflows, skills, AGENTS.md, scripts, tests; about 55 files)
  is updated;
- the structural lint, run against the single English copy;
- the one `sync` path migration for derived projects (see *Retired paths*).

**PR 2 — languages (#65), on top of PR 1:**
- `language:` in `wiki.yaml` and the instructions that defer to it;
- `label_de`/`title_de` → `_system/i18n/de.yaml`, added to the mirror list;
- `_system/templates/de/`;
- `reference:` on framework pages and the move to `docs/req42/<lang>/`;
- a dashboard release that reads `language` and the catalogs.

PR 2 mostly adds files; besides the `language:` stop it needs little migration.

### Compatibility safeguards

- **Dashboard first.** Dashboard release N reads `language` and the catalogs,
  and still accepts inline `label_de`/`title_de`. The product sets its
  `dashboard_version` to ≥ N in PR 2.
- **Sync stops on an old pin.** Pins are kept on sync, so `sync` **stops before
  changing anything** when the project's pinned `dashboard_version` is older
  than N and tells the human to raise it first. A warning is not enough: the
  pinned dashboard could not read the catalogs that replace the removed inline
  labels.
- **The inline fallback stays.** `./dashboard.sh update` pins the latest
  release without checking whether the wiki has migrated, so an unsynced
  German wiki could otherwise jump to a release that ignores its inline
  labels. The fallback can be dropped only once `dashboard.sh update` refuses a
  release the wiki's format does not satisfy.

### Retired paths

`sync` never deletes what it no longer ships: `docs` is a merge directory, and
a mirror directory that leaves the list (`_templates/`) is simply no longer
touched. The product therefore gains a short **retired paths** list
(`_templates/`, `docs/req42/README.md`, `docs/req42/req42-framework-DE.md`).

- A retired path is a **planned deletion** and goes through the same sync
  preflight as every other deletion: dirty, staged, ignored and untracked
  files block it.
- On top of that a file is removed only when it is byte-identical to the last
  shipped version; `sync` reports any it kept because the project changed it.
- Wiki pages that link an old path (in meta: ISS-004, ISS-005, ISS-019) are
  updated in the same change; in derived wikis `sync` lists such links for the
  human and does not rewrite project pages.
- The export and dirty-file fixtures in `test-new-project.sh` move to the new
  paths, and a separate test covers retired-path cleanup (removed when
  unchanged, kept and reported when changed, blocked when dirty).

## Scope of "English-only"

After both PRs an English project's dashboard and its agent-read files contain
no German. German exists only in files explicitly labelled by language:
`_system/templates/de/`, `_system/i18n/de.yaml` and `docs/*/de/`. These ship
but are never read in an English project. Quoted original-language terms in
framework docs (e.g. "Ziele sind Anforderungen") are citations, not product
language; they stay quoted with an English gloss.

isaqb-atrium's immediate need is the label catalog and the dashboard change.
If it is urgent, those can be pulled forward from PR 2: they do not depend on
the template split.

## Alternatives considered

- **A. English-only product** (#65, option A): drop `label_de`, `title_de` and
  the German framework text. Rejected: it deletes official translations the
  DACH audience needs and we would bring back later.
- **One English template set plus a catalog of headings**, keyed by section ids
  (as `<!-- s:vision -->` comment markers, or as `template-sections:` on the
  type page). Rejected: templates also carry placeholder text that lands on the
  page, which a heading catalog does not cover; an agent translating on the fly
  from English template plus catalog needs more context and makes more
  mistakes than one reading a translated template; and markers would be copied
  into every wiki page.
- **#77 option B, template inside the type page.** Rejected for multilanguage:
  a translation would need a copy of the whole type page, guidance and
  metamodel record included.
- **Reading copies inside the metamodel.** Rejected: hundreds of lines of prose
  would dilute a small, machine-readable, linted metamodel; the `reference:`
  field gives the same single source for the path.

## Open questions

- Does the dashboard read `_templates/` or locate sections in wiki pages by
  heading text? Its source is in a separate repository. If it does, PR 1 or 2
  must include the matching dashboard change.
- Where exactly do notation templates live: `_system/templates/<lang>/` next
  to the type templates (e.g. `notation-ears.md`), or a folder of their own?
- Deriving the frontmatter skeleton from `fields:` (#77 option C): later, or
  never?
