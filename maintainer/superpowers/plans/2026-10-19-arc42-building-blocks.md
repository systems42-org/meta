# arc42 Building Blocks + Decision Drivers Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add the arc42 Building Block View (type `building-block`) and a typed `drivers:` traceability link from decision records and building blocks to requirements, in the metamodel and the dashboard of isaqb-atrium.

**Architecture:** First bring atrium onto meta's current product (decision records, explicit metamodel) with `migrate-decisions` + `sync`, re-applying atrium's own product changes. Then add metamodel instance pages and templates (no new constructs), the catalog entry for A2, pure projection functions in `app.py` (tree, white box, addressed-by), and routes/templates that render them. Backported to meta later via `harvest`.

**Tech Stack:** Markdown + YAML frontmatter, Python 3 / Flask / Jinja, mermaid (client-side), cytoscape; tests are plain-assert scripts (`.venv/bin/python tests/test_x.py`).

**Spec:** `docs/superpowers/specs/2026-10-19-arc42-building-blocks-design.md` (copy of meta's, branch `arc42-metamodel`)

## Global Constraints

- Metamodel pages, templates, code, comments: **English**. Atrium wiki content stays German (titles German, filenames English — atrium's own rules).
- Names: type `building-block`, prefix `BB`, folder `wiki/building-blocks/`, template `_templates/building-block.md`, section `A2`, route `/arc42/building-blocks`; fields `parent`, `drivers`, `decisions`, `uses`, `location`; relations `drivers` (inverse `addressed-by`), `shaped-by` (field `decisions`, inverse `shapes`), `uses` (inverse `used-by`); semantics `rationale`, `dependency`.
- `drivers:` targets: goal, use-case, functional-requirement, quality-requirement, constraint. Optional everywhere; empty is valid; never a lint error.
- Level 1 = a BB whose `parent:` is empty, points at any CTX page, or points at a page that does not exist.
- Inverses (`addressed-by`, `shapes`, `used-by`, children) are projected, never stored.
- DR frontmatter `drivers:` is the single source; the body's "Decision Drivers" section stays prose.
- Run tests from `_system/apps/dashboard/`: `for t in tests/test_*.py; do .venv/bin/python "$t" || echo "FAILED: $t"; done`. Lint from repo root: `_system/apps/dashboard/.venv/bin/python _system/scripts/metamodel-lint.py`.

## Review Focus

1. A `parent:` cycle (BB-A → BB-B → BB-A) must not hang or recurse forever; both blocks still appear once in the tree. → Task 3 test `test_tree_survives_parent_cycle`.
2. Links to pages that don't exist (`drivers`, `uses`, `decisions`, `parent`) are skipped, never a 500. → Task 3 `test_dangling_links_are_skipped`, Task 4 `test_bb_page_with_dangling_links_renders`.
3. A vault with building blocks but no context page still shows its level-1 blocks. → Task 3 `test_level_one_without_context`.
4. `drivers:` written as a bare stem, a `[[wikilink]]`, or `[[stem|alias]]` all resolve. → Task 3 `test_driver_link_forms`.
5. A requirement page lists a DR/BB once — under "Addressed by", not again under inbound links. → Task 4 `test_addressed_by_not_duplicated`.

---

### Task 1: Bring atrium onto meta's current product

**Files:** whole product paths (sync); `wiki/decisions/` (migration); restore atrium-specific hunks.

**Interfaces:**
- Produces: atrium with `wiki/decisions/DR-004…DR-008`, meta's `_system/metamodel/` (14 types), dashboard with `/decisions`, `/metamodel`; atrium brand, README, compose name, German-title/content rules intact.

- [ ] **Step 1:** `cd ../meta && _system/scripts/new-project.sh migrate-decisions ../isaqb-atrium`; review `git -C ../isaqb-atrium status`; expect `_system/adr/` gone, `wiki/decisions/DR-004…008` present.
- [ ] **Step 2:** Commit in atrium: `method: migrate ADRs to wiki decision records (DR-004..008)`.
- [ ] **Step 3:** `cd ../meta && _system/scripts/new-project.sh sync ../isaqb-atrium` (meta on branch `arc42-metamodel`).
- [ ] **Step 4:** Re-apply atrium's own product changes with 3-way merge, product paths only, in this order: `d1589a4` (brand mark), `738cd54` (ADR-0005 rollout), `d787fff` (compose name), `e0d4085` (README), `0e76669` (German titles), `7bc2608` (.obsidian graph): `git show <c> -- <product paths> | git apply --3way`. Resolve conflicts keeping meta's newer structure plus atrium's rule. Where a re-applied hunk cites an ADR, cite the DR number.
- [ ] **Step 5:** Verify: lint prints `OK — 14 types`; all dashboard tests pass; `grep -rn 'atrium-mark' _system/apps/dashboard/templates` hits `base.html` and `index.html`; `grep -n 'German' CLAUDE.md` hits.
- [ ] **Step 6:** Commit: `method: sync product from meta (decision records, metamodel); keep atrium brand and language rules`.

### Task 2: Metamodel + templates + catalog for building blocks and drivers

**Files:**
- Create: `_system/metamodel/types/type-building-block.md`, `_system/metamodel/relations/rel-drivers.md`, `rel-uses.md`, `rel-shaped-by.md`, `_system/metamodel/projections/proj-bb-tree.md`, `proj-whitebox.md`, `proj-addressed-by.md`, `_templates/building-block.md`, `wiki/building-blocks/.gitkeep`
- Modify: `_system/metamodel/relations/rel-parent.md` (edges), `types/type-decision-record.md` (+`drivers`), `_templates/decision-record.md` (+`drivers: []`), `frameworks/fw-arc42.md` (A2 `types: [building-block]`, `scope: in`), `meta-metamodel.md` (semantics `rationale`, `dependency`), `_system/apps/dashboard/catalog.py` (A2 `folders: ["building-blocks"]`, `href: "/arc42/building-blocks"`, `slug: "building-blocks"`, `scope: "in"`), `app.py` dictionaries `_TYPE_FOLDER["BB"]="building-blocks"`, `_TYPE_LABEL["BB"]="Building blocks"`, `FOLDER_LABELS["building-blocks"]="Building block"`, `_REL_TYPE_ORDER` (BB after DR)
- Test: `tests/test_metamodel_page.py` (type count 15), `tests/test_metamodel_lint.py`

**Interfaces:**
- Produces: frontmatter contract — BB: `parent` (link), `drivers` (link-list), `decisions` (link-list), `uses` (link-list), `location` (scalar); DR: `drivers` (link-list).

- [ ] **Step 1:** Change `test_metamodel_page.py`: `assert len(mm["types"]) == 15`; run it → FAIL.
- [ ] **Step 2:** Write the metamodel pages, templates, folder, catalog and dictionary entries above. `rel-parent` gains edges `building-block → building-block (0..1)` and `building-block → context (0..1, level 1)`. `rel-uses` edges: `building-block → building-block`, `building-block → external-interface`. `rel-drivers` edges from `decision-record` and `building-block` to the five driver types. BB template body sections: Purpose/Responsibility, Interfaces, Quality/Performance (optional), Open issues (optional).
- [ ] **Step 3:** Lint → `OK — 15 types, 15 relations, 18 blocks, 9 projections, 3 rules`; all dashboard tests pass.
- [ ] **Step 4:** Commit: `method: building-block type, drivers/uses/shaped-by relations, A2 in scope`.

### Task 3: Projections (pure functions in `app.py`)

**Files:**
- Modify: `_system/apps/dashboard/app.py` (new section `# --- arc42 building blocks (A2) ---` after the FR hierarchy section)
- Create: `tests/test_building_blocks.py`, fixtures `tests/fixtures/wiki/building-blocks/BB-001…BB-005`, a DR fixture with `drivers:` in `tests/fixtures/wiki/decisions/`, a QR fixture in `tests/fixtures/wiki/quality-requirements/` if missing

**Interfaces:**
- Produces:
  - `build_bb_tree() -> list[dict]` — level-1 nodes, each `{"stem", "id", "title", "status", "url", "children": [...]}`, sorted by id; every BB appears exactly once.
  - `build_whitebox(stem: str | None) -> str | None` — mermaid flowchart of the children of `stem` (`None` = level 1): children as boxes, `uses` among them and to EIFs as arrows, EIFs as neighbour boxes; `None` when there are no children.
  - `links_of(page: Page, field: str) -> list[str]` — existing target stems of a link-list/link field, accepting bare stem, `[[stem]]`, `[[stem|alias]]`.
  - `build_drivers(stem: str) -> list[dict]` — the page's `drivers` grouped like `build_relations_panel` groups (`{"type","label","links"}`).
  - `build_addressed_by(stem: str) -> list[dict]` — DR and BB pages whose `drivers` contain `stem`, same group shape.

- [ ] **Step 1:** Write tests: `test_tree_levels` (fixture: BB-001, BB-002 level 1 under CTX/empty parent; BB-003, BB-004 children of BB-001), `test_tree_survives_parent_cycle` (BB-005 ↔ a cycle partner: both appear once), `test_level_one_without_context` (WIKI_DIR without context folder pages still gives level-1 roots), `test_whitebox_has_children_and_uses` (`build_whitebox("BB-001-…")` contains both child ids, an arrow `-->` for their `uses`, the EIF id), `test_whitebox_none_for_leaf`, `test_driver_link_forms`, `test_dangling_links_are_skipped`, `test_addressed_by_lists_dr_and_bb` (the QR fixture is addressed by the DR fixture and a BB).
- [ ] **Step 2:** Run → FAIL (`AttributeError: build_bb_tree`).
- [ ] **Step 3:** Implement the five functions; reuse `_stem_of_link`, `load_folder`, `_page_url`, `title_index`; cycle guard with a visited set; mermaid styling copied from `build_context_diagram`.
- [ ] **Step 4:** Run → PASS; full suite passes.
- [ ] **Step 5:** Commit: `method: building-block tree, white box and addressed-by projections`.

### Task 4: Routes and templates

**Files:**
- Modify: `app.py` (route `/arc42/building-blocks`; `page_detail` for `building-blocks` and `decisions`; `fr_view`; `build_relations_panel` gets an `exclude: set[str]` param), `templates/detail.html`, `templates/fr.html`
- Create: `templates/building_blocks.html`
- Test: `tests/test_building_blocks.py`, `tests/test_empty_vault.py` / `tests/test_populated_render.py` (`/arc42/building-blocks` in route lists)

**Interfaces:**
- Consumes: Task 3 functions.
- Produces: `_addressable` = folders `goals, use-cases, functional-requirements, quality-requirements, constraints`.

- [ ] **Step 1:** Tests: `test_a2_route_renders_tree` (200, contains level-1 and level-2 ids, mermaid block), `test_bb_page_shows_whitebox_and_drivers` (BB-001 page has `language-mermaid` and the QR id under "Drivers"), `test_bb_page_with_dangling_links_renders` (200), `test_dr_page_shows_drivers`, `test_qr_page_addressed_by` ("Addressed by" + DR id + BB id), `test_fr_page_addressed_by`, `test_addressed_by_not_duplicated` (the DR id appears once on the QR page), add `/arc42/building-blocks` to empty/populated route lists.
- [ ] **Step 2:** Run → FAIL.
- [ ] **Step 3:** Implement: list view (tree as nested `<ul>` + level-1 white box), detail additions (white box, "Drivers", "Decisions", "Used by" from projected `uses` inverse), "Addressed by" panel on addressable folders and FR pages, inbound panel excludes stems shown under "Addressed by".
- [ ] **Step 4:** Run → PASS; full suite passes; render `/arc42` area page once by hand (A2 tile is live).
- [ ] **Step 5:** Commit: `method: A2 building-block view, drivers and addressed-by on detail pages`.

### Task 5: Metamodel page colours and glossary layer

**Files:** `static/style.css` (`--layer-bb-ink` both themes, `.mm-dot-bb`), `app.py` glossary ego layers (`("BB", "Building blocks")`), `templates/glossary_graph` layer buttons if listed explicitly; Test: `tests/test_metamodel_page.py`, `tests/test_glossary_graph*.py`

- [ ] **Step 1:** Test: `test_every_type_has_a_colour_token_in_both_themes` (already exists → currently FAIL for BB); new assert that a GLO fixture related to a BB yields `layer_counts["BB"] == 1`.
- [ ] **Step 2:** Run → FAIL. **Step 3:** Implement. **Step 4:** Run → PASS.
- [ ] **Step 5:** Commit: `method: building-block colour and glossary layer`.

### Task 6: Records, docs, first content check

**Files:** `wiki/decisions/DR-009-arc42-building-blocks-and-drivers.md` (atrium's next DR number; English, method decision), `CLAUDE.md` (type table: 15 types, BB row), `CHANGELOG.md`, `_system/workflows/capture.md`, `.claude/skills/requirements-wiki/SKILL.md`, `_system/apps/dashboard/help.md`, `_system/index.md`, `_system/log.md`

- [ ] **Step 1:** Write DR-009 (options: typed field vs `related:`; page per block vs per white box; all sections vs incremental; outcome per spec) and the doc changes (capture: fill `drivers:` when a source names a reason; BB naming German title per atrium rules).
- [ ] **Step 2:** Lint OK, full suite passes, `/metamodel` renders with A2 frame (Flask test client).
- [ ] **Step 3:** Commit: `method: DR-009 arc42 building blocks and decision drivers; docs`.
