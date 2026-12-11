# arc42, first increment: building blocks, decision drivers, traceability

Date: 2026-10-19 · Branch: `arc42-metamodel` (stacked on `harvest-atrium-metamodel`, PR #22)
Source: arc42 template V9.0-EN with help (July 2025), `isaqb-atrium/raw/arc42-template-EN-withhelp-markdown/`

## Intent

Bridge requirements and architecture. A reader looking at an architecture
decision or a building block sees **which requirements it rests on**; a reader
looking at a requirement sees **which architecture answers it**. The `/metamodel`
page explains the kinds of things and how they connect; the glossary graph
explains the domain words architecture content uses.

The first user is isaqb-atrium (content in German; metamodel and templates in
English). The method lives here in meta and reaches atrium by `sync`.

## Goals

1. A **typed, lightweight traceability link** from architecture to requirements,
   carried by both decision records and building blocks.
2. **Building blocks** as a content type: one page per block, levels via `parent:`.
3. Dashboard: the arc42 **Building Block View** (A2) as a live section, the
   reverse "addressed by" view on requirement pages, and both visible in
   `/metamodel` and the glossary term network.

## Non-goals (this increment)

- Solution Strategy (A1), Runtime View (A4), Deployment View (A3), Crosscutting
  Concepts (A5): stay `scope: planned`. They come after the human has used
  building blocks in atrium.
- Technical debt (arc42 section 11): no new type; stays with Issues.
- Interfaces as their own type (arc42 "important interfaces"): described in the
  block's body for now.
- Migrating atrium's content or running `sync` (separate step after merge).

## Anti-goals

- **No heavy traceability.** No coverage matrix, no mandatory link, no
  cardinality enforcement, no "every FR must be addressed" rule. A missing driver
  is not a lint error.
- **No stored inverses.** "Addressed by" is always projected, never written on the
  requirement page.
- **No hand-drawn white boxes.** A block's decomposition diagram is projected from
  its children; it is never a stored image or mermaid block.

## Decided with the human

- The link is a **typed field** (not `related:`), lightweight.
- **Both** decision records and building blocks carry it.
- **One page per building block**; levels via `parent:`. A level-1 block's
  `parent:` is the system's context page (`CTX-…`); deeper blocks point to their
  parent block. The block page is the black box; its white box (children,
  diagram) is projected by the dashboard.
- **Context stays one meta-class in one area**: scope & context (C3) is shared by
  requirements and architecture. arc42's business and technical context are not
  separate types. When architecture decides to put a service or thing out of scope,
  it adds technical interfaces as ordinary external interfaces (`EIF-…`) in C3;
  building blocks reach them through `uses:`.
- Domain terms tie architecture content to the glossary (the existing "same
  concept, link each other" idea extended to building blocks).
- Scope: building blocks + decisions + the driver link first, **including `uses:`**
  (block dependencies), so the white box is a diagram, not a list.
- **Use cases can be drivers**, alongside goals, FRs, QRs and constraints.
- Language: metamodel and templates EN; atrium content DE.

## The design

### 1. Relation `drivers` (new)

- Field `drivers:` (link-list), directed, semantics `rationale`, inverse
  `addressed-by`, `inverse_stored: false`.
- Edges: from `decision-record` and `building-block` to `goal`, `use-case`,
  `functional-requirement`, `quality-requirement`, `constraint`.
- Name follows MADR's "Decision Drivers" section, so a DR's frontmatter
  `drivers:` and its optional body section say the same thing.
- Optional on every page; empty list is valid.

### 2. Type `building-block` (new, section A2)

- Prefix `BB`, folder `wiki/building-blocks/`, template
  `_templates/building-block.md`, lifecycle `content`, label "Building block" /
  `label_de` "Baustein", naming "the block's name".
- Fields (beyond universal):
  - `parent` (link) → `building-block` or `context`. A block whose `parent:` is
    empty or points at any CTX page counts as **level 1**; the tree shows level 1
    under the system name (`wiki.yaml`), so a vault with no or several context
    pages still works.
  - `drivers` (link-list) → see §1 (arc42 black box: "fulfilled requirements",
    "quality/performance characteristics").
  - `decisions` (link-list) → `decision-record`: the decisions that shaped
    this block. New relation `shaped-by`, inverse `shapes` projected.
  - `uses` (link-list) → `building-block` or `external-interface`: static
    dependencies; these are the edges of the white-box diagram. New relation.
  - `location` (scalar, optional): directory / module / package in the code.
- Body sections from the arc42 black-box template: Purpose/Responsibility,
  Interfaces, (optional) Quality/Performance, (optional) Open issues → `[[ISS-…]]`.
- Domain terms: a block names the glossary terms it implements in `related:`
  (symmetric, so the term links back, per the existing reciprocity rule).

### 3. Changes to existing metamodel pages

- `rel-parent`: add edges `building-block → building-block` (0..1) and
  `building-block → context` (0..1, level 1).
- `type-decision-record`: add field `drivers`; template
  `_templates/decision-record.md` gets `drivers: []` with a comment. The
  frontmatter is the **single source**: the body's "Decision Drivers" section
  keeps prose about the forces only and does not repeat the links; the dashboard
  renders the linked drivers from frontmatter. Existing DR-001…DR-035 are **not
  backfilled** in this increment.
- `fw-arc42`: A2 `types: [building-block]`, `scope: in`.
- `meta-metamodel`: semantics list gains `rationale` and `dependency`.
- New projection pages: `proj-bb-tree` (the level tree under the context node)
  and `proj-whitebox` (a block's children + their `uses` edges);
  `proj-addressed-by` (reverse `drivers` on requirement pages).
- The lint passes with 15 types; meta gets `wiki/building-blocks/.gitkeep`;
  `test_metamodel_page.py`'s type count follows.

### 4. Dashboard

- Catalog A2: `folders: ["building-blocks"]`, `href: /arc42/building-blocks`,
  `scope: in`.
- `/arc42/building-blocks`: the tree, level 1 under the system (context node),
  as an indented list with mermaid overview of level 1 and its `uses` edges.
- Block detail page: black box (frontmatter + body) plus projected white box
  when it has children (mermaid flowchart: children as boxes, `uses` as arrows,
  external interfaces as neighbour boxes), and "drivers" listed by type.
- Decision record pages and `/decisions`: show `drivers` grouped by type.
- Requirement pages (goal, UC, FR, QR, CON; FRs on their own
  `/functional-requirements/<stem>` route too): an "Addressed by" panel listing DRs
  and BBs whose `drivers:` point here. Absent when empty. Those pages are left out
  of the generic inbound-links panel so nothing is listed twice.
- `/metamodel`: falls out of the metamodel pages (A2 group frame, new arrows);
  add a `--layer-bb-ink` colour token in both themes and a `.mm-dot-bb` rule.
- Glossary term network: BB neighbours get their own layer button (they appear
  through the term's reciprocal `related:` link, which inspect already repairs).

### 5. Records and docs

- DR-036 (draft): arc42 enters the metamodel as instances, starting with A2 and
  the `drivers` relation; names the options weighed (typed field vs `related:`;
  page per block vs page per white box; all sections vs incremental).
- `CLAUDE.md` type table (15 types), `CHANGELOG.md`, `_system/index.md`, log entry.
- Workflows/skills: `capture.md` and the `requirements-wiki` skill mention the
  new type and that `drivers:` is filled when the source names a reason.
- Tests: metamodel lint; dashboard tests for the A2 route, white-box projection
  (pure function), addressed-by panel, empty vault renders.

## Left to the builder

- Exact mermaid styling of the tree and white box (reuse the context-diagram look).
- Whether the A2 page uses a mermaid overview or an indented list only when
  level 1 has more than ~12 blocks.
- Fixture pages for tests.
- Wording of template comments.

## Agent's calls (not confirmed by the human)

- Field name `drivers` (from MADR); relation names `shaped-by`, `uses`.
- Stakeholders are not driver targets.
- Prefix `BB`, folder `building-blocks`.
- Level 1 = `parent:` empty or any CTX page.
- DR frontmatter `drivers:` is the single source; no backfill of DR-001…035.
