# Three-area dashboard (Requirements · Architecture · Commons) — design spec

**Date:** 2026-10-11 · **Branch:** `new-project-script-and-skill` (new branch to be cut for implementation) · **Status:** agreed with the human, pending review of this file

## Why

Systems42 covers requirements (req42), architecture (arc42) and a shared layer of
sections used by both, the Commons. The dashboard today shows only the req42 side:
a home page with eleven tiles in req42 block order (ADR-0025, amended by ADR-0032).
It has no place for architecture, and it tells a different story from the published
Systems42 sections diagram (`systems42-sections-en-v2.svg`), which moves Stakeholders,
Scope, Quality, Constraints, Domain Terms and Risks out of req42 into a Common cabinet
and numbers sections R1–R6, A1–A6, C1–C6.

The human also wants small projects to be able to reduce what the dashboard shows, a
configuration form inside the dashboard, a hamburger menu that collects the footer
buttons, and a help page.

## Scope

**In:** the dashboard shell — home page, area pages, section catalog, visibility
configuration and its form, hamburger menu, help page, area colours, footer copy, ADR.

**Out (planned follow-on):** the arc42 content types and folders in `wiki/`, and
solution-decision records. These will be prototyped in a fresh project created with
`/new-project`, then synced back into this repository. The Architecture area ships
*visible and empty* so that follow-on is a catalog change (add folders to A1–A6), not a
dashboard rewrite.

## Audience and tone

Unchanged from the 2026-09-07 spec: workshop participants, product owners, analysts,
requirements engineers and now architects; projector plus own devices; calm,
document-like, flat identity (ADR-0025). The two-peaks structure is borrowed from the
Twin Peaks model (requirements peak, architecture peak, the agent working in the valley
between them); the dashboard adopts the *structure*, not the mountain illustration.

## Decisions

### 1. Information model: three areas, eighteen sections, one catalog

One catalog in `app.py` replaces `REQ42_BLOCKS` and the tile list in `index()`, so the
block metadata lives in exactly one place (closing the duplication noted in ADR-0025's
consequences). Each **area** has a key, label, subtitle, route and colour token; each
**section** has an ID from the diagram, label, wiki folders, route, scope flag and note.

| Area | Route | Subtitle | Sections |
|---|---|---|---|
| Requirements | `/req42` | goals, needs, constraints | R1 Vision & Goals (`goals`) · R2 Resources & Staff (out of scope) · R3 Functional Requirements (`functional-requirements`) · R4 Supporting Models (`use-cases`, `activity-models`, `data-models`) · R5 Team Structure (out) · R6 Roadmap (out) |
| Architecture | `/arc42` | structure, interfaces, decisions | A1 Solution Strategy · A2 Building Block View · A3 Deployment View · A4 Runtime View · A5 Crosscutting Concepts · A6 Architecture Decisions — all with **no folders yet**, rendered as "not captured yet" |
| Commons | `/commons` | shared by both peaks | C1 Quality Requirements (`quality-requirements`) · C2 Constraints (`constraints`) · C3 Scope & Context (`context`, `external-interfaces`) · C4 Stakeholders (`stakeholders`) · C5 Domain Terms (`glossary`) · C6 Risks & Assumptions (`issues`) |

Rules:

- Section order within an area follows the diagram's ID order.
- The three "deliberately not captured" req42 sections (R2, R5, R6) keep today's
  behaviour: inactive tile with the note, no route. They replace the old blocks 09–11.
- `_system/adr/` (method decisions about the wiki itself) does **not** move into A6.
  ISS-018 already records that those are not solution-architecture decisions. They keep
  `/adrs` and appear in the valley as a secondary link.
- Section routes are unchanged: `/goals`, `/stakeholders`, `/glossary`, `/issues`,
  `/req42/backlog`, `/req42/models`, `/req42/quality`, `/req42/constraints`,
  `/req42/scope`. Existing links and bookmarks keep working. (The `/req42/<slug>` routes
  keep their prefix even for Commons sections; renaming them is not worth the churn.)
- `/req42` changes meaning: from the twelve-block reading-order overview to the
  Requirements area page. `/arc42` and `/commons` are new.

### 2. Pages

**Home `/`.** Hero unchanged (mark, name, tagline, join code; brand omitted in the
topbar per ADR-0032). Then the three-part layout:

```
┌──────────────────────┐ ┌──────────────┐ ┌──────────────────────┐
│ REQUIREMENTS         │ │ valley       │ │ ARCHITECTURE         │
│ goals, needs, constr.│ │ vault status │ │ structure, interf.,  │
│ n pages · maturity   │ │ latest 5     │ │ decisions            │
│ k open issues        │ │ changes      │ │ not captured yet     │
│ R1 · R3 · R4         │ │ top open     │ │ A1 … A6              │
└──────────────────────┘ │ issues       │ └──────────────────────┘
                         │ method ADRs →│
                         └──────────────┘
┌──────────────────────────────────────────────────────────────────┐
│ COMMONS — shared by both peaks                                    │
│ n pages · maturity · k open issues                                │
│ C1 Quality · C2 Constraints · C3 Scope · C4 Stakeholders · C5 … │
└──────────────────────────────────────────────────────────────────┘
```

- An **area tile** shows: eyebrow (area key), label, subtitle, page count over all its
  visible sections' folders, maturity bar, open-issue flag (union over folders, as today),
  and its visible sections as a single line of links. Click anywhere → area page.
- The **valley** holds what was the vault status strip, the "Latest changes" tile, the
  open-issue summary from the "Issues" tile, and a link to `/adrs`. The separate Issues,
  Architecture decisions and Latest changes tiles are removed from home; Issues remains a
  section (C6) and a nav entry.
- On narrow screens the layout stacks: Requirements, Architecture, Commons, valley.

**Area page `/req42` · `/arc42` · `/commons`.** Breadcrumb Home › Area; heading with
the area subtitle; the area's maturity bar; then its visible sections as tiles in
today's tile style (eyebrow = section ID + label, count, maturity, open-issue flag,
relation-ranked preview rows, links). Vision keeps its special tile body (claim +
objectives), Backlog keeps its epic rows, Supporting Models keeps its per-type rows.
Inactive and "not captured yet" tiles render without counts.

**Section pages.** Unchanged except the breadcrumb, which gains the area level:
Home › Commons › Stakeholders.

**Help `/help`.** Rendered from `_system/apps/dashboard/help.md` (markdown, same
renderer as wiki pages). Two parts on one page: *Reading this dashboard* (areas and the
valley, tiles, maturity bars, open-issue flags, shortcuts, the Configure dialog and who
may save it, reload/disconnect) and *The Systems42 model in brief* (the sections
diagram as inline SVG, one paragraph each on req42, arc42, Commons, and the three
colours). Links to `docs/` for depth; no extra mount. The diagram
`systems42-sections-en-v2.svg` is copied into `static/` since it lives outside the
repository today.

### 3. Navigation chrome

- **Top nav** keeps ADR-0032's five entries (Goals · Stakeholders · Backlog · Quality ·
  Issues) and ⌘K search. Nav is about frequency of use, not cabinet ownership; ADR-0032
  is not amended.
- **Hamburger menu**, right end of the topbar on every page (home included): Configure ·
  Theme (light/dark) · Who's here · Help · Reload · Disconnect all. "Disconnect all"
  stays hidden unless the tab is the facilitator (same `is_facilitator` signal as
  today). The menu is a plain `<details>`/button + list, keyboard-reachable, closes on
  Escape and outside click.
- **Footer** loses the four buttons. Title line becomes "Live view · {system} wiki
  dashboard". Sub-line: "wiki read-only" replaces "read-only" (see 4); the link row
  becomes Requirements · Architecture · Commons · Glossary · ADRs · Help.
- **Area colour bar.** A 3 px bar under the topbar on area and section pages in the
  area's colour, so the header says which cabinet you are in. Home has no bar.

### 4. Visibility configuration and its form

**File.** `_system/dashboard.yaml`, owned by the dashboard, mounted **read-write** at
`/config/dashboard.yaml` (env `DASHBOARD_CONFIG`, exported by `dashboard.sh`). It is
the only thing the dashboard ever writes; `wiki/`, `_system/adr/`, `raw/sources/` and
`wiki.yaml` stay read-only mounts. `wiki.yaml` stays identity only (name, tagline).

```yaml
# Dashboard settings — written by the dashboard's Configure dialog, also hand-editable.
hidden: []   # area keys (requirements | architecture | commons) or section IDs (R2, C6, …)
```

Semantics: everything is visible by default (hide list, option 1 of three discussed).
A hidden **section** drops its tile from the area page, its link from the area tile,
and its nav entry; its routes and search hits remain. A hidden **area** drops its home
tile, area page link and colour bar; its section routes remain reachable by URL.
Unknown entries produce one warning line on the home page, visible to everyone, never an
error. Missing file = empty hide list.

**Form.** "Configure" opens a dialog (`<dialog>`) listing the three areas as group
headings with one checkbox per section, checked = visible, plus an area-level checkbox.
Save → `POST /config` with the resulting hide list → server rewrites
`dashboard.yaml` whole (comment header + `hidden:` list), reloads the data (same path as
`/reload`), responds 200 → the page reloads. Only the facilitator may save (`403`
otherwise); non-facilitators see the dialog disabled with "Only the facilitator (Yoda)
can change this. Edit `_system/dashboard.yaml` by hand otherwise." Theme stays a
per-browser `localStorage` preference as today, not part of this file.

**Product/project split.** `_system/dashboard.yaml` is project state: `make new`
creates it with an empty hide list (next to the generated `wiki.yaml`); `make sync`
leaves it alone (it is not under any mirrored dir). `new-project.sh`'s generator and
`test-new-project.sh` are extended accordingly.

### 5. Colour

Three area tokens derived from the diagram's palette, defined in both themes and
contrast-checked (≥ 4.5:1 for text on panel background, ≥ 3:1 for the hairline):

- `--area-req` blue (diagram `#b9d4f7` family) · `--area-arc` green (`#bfe8bf` family)
  · `--area-org` red (`#f6b5b5` family, for R2/R5/R6 — organisation and project).
- Used in exactly three places: area-tile eyebrow + top hairline on home; area-page
  heading band; the 3 px bar under the topbar. Shared Commons sections C3, C4, C6 get a
  two-colour hairline (blue + green, or red + green for C6 as drawn), no gradient fill.
- The existing interaction accent is untouched: area colour means *place*, accent
  means *action*. No gradients, no fills — ADR-0025's flat identity stands.

### 6. Testing

Plain-Python tests in the existing style (no pytest), run one by one from the dashboard
venv as today (there is no `make test` target):

- `test_home_layout.py` rewritten: three area tiles in order, valley present, section
  link lines, no Issues/ADR/Changes tiles, nav list and single brand still pinned.
- `test_areas.py` (new): catalog integrity (every wiki folder belongs to exactly one
  section; every section ID unique; A-sections have no folders), area pages render each
  visible section, breadcrumb carries area, `/req42` no longer lists blocks 09–11.
- `test_dashboard_config.py` (new): missing file → nothing hidden; hidden section
  removes tile/nav/link but route still 200; hidden area removes home tile; unknown
  entry → warning; `POST /config` 403 for non-facilitator, 200 + file rewritten + data
  reloaded for facilitator; file round-trips through the form.
- `test_menu.py` (new): menu on every page incl. home, entries in order, Disconnect
  hidden unless facilitator, footer buttons gone, footer copy "wiki dashboard".
- `test_help.py` (new): `/help` renders, embeds the diagram SVG, links to docs.
- `test_design_tokens.py` extended: six area tokens exist in both themes, contrast
  checks.
- `test-new-project.sh` extended: `dashboard.yaml` created on `new`, untouched on `sync`.
- Populated-vault render (`test_populated_render.py`) stays green.

### 7. Records

- **ADR-0033** "The dashboard follows the Systems42 sections diagram: three areas, two
  levels, a hide-list configuration written by the dashboard". Amends ADR-0025 point 1
  (home order) and point 9 (status strip → valley); amends ADR-0022's "read-only"
  statement to "writes only its own settings file"; leaves ADR-0032 intact.
- `_system/index.md` ADR line, `_system/log.md` entry, `CHANGELOG.md` entry.
- Help page and `docs/GETTING-STARTED.md` mention the menu, Configure and
  `_system/dashboard.yaml`.

## Open follow-on (not in this spec)

- arc42 content types, folders, templates and solution-decision records (prototype in a
  `/new-project` vault, sync back; then fill the A1–A6 `folders`).
- Whether `/req42/<slug>` routes for Commons sections should move to `/commons/<slug>`.
