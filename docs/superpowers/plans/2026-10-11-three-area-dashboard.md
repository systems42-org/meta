# Three-area dashboard Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Restructure the dashboard into Requirements · Architecture · Commons with a two-level home, a hide-list configuration editable from a facilitator-only dialog, a hamburger menu, a help page and area colours.

**Architecture:** A single section catalog (`catalog.py`) replaces the hard-coded `REQ42_BLOCKS` and the tile list in `index()`; every page derives areas, sections, breadcrumbs and the colour bar from it. Visibility is a hide list in `_system/dashboard.yaml`, the only file the dashboard writes, read per request like `wiki.yaml` and rewritten in place by `POST /settings`. The home page shows area tiles plus a "valley" of vault activity; `/req42`, `/arc42`, `/commons` show section tiles rendered by one shared macro.

**Tech Stack:** Python 3.12, Flask 3.0.3, PyYAML, Jinja2 templates, plain CSS custom properties, vanilla JS, plain-`assert` test scripts (no pytest), Docker compose, bash.

**Spec:** `docs/superpowers/specs/2026-10-11-three-area-dashboard-design.md`

## Global Constraints

- All work on a new branch `three-area-dashboard` cut from `new-project-script-and-skill`.
- Dashboard dir is `_system/apps/dashboard/`; tests run as `.venv/bin/python tests/test_x.py` from that dir (no pytest, no runner). The whole suite: `for t in tests/test_*.py; do .venv/bin/python "$t" || echo "FAILED: $t"; done` — must print no `FAILED:` before any commit.
- Flat identity (ADR-0025): no `linear-gradient`/`radial-gradient` in `style.css`, no emoji in templates or `app.py`, one radius token, hairline borders. `tests/test_design_tokens.py` enforces this; every new template class needs a CSS rule.
- Every colour token exists in both `:root` and `:root[data-theme="light"]`.
- Plurals only via the `noun`/`plural` macros from `_macros.html` (never an inline ternary).
- The dashboard writes exactly one file: `_system/dashboard.yaml`. `wiki/`, `_system/adr/`, `raw/sources/`, `wiki.yaml` stay read-only.
- Nav stays `Goals · Stakeholders · Backlog · Quality · Issues` with ⌘K / Ctrl K search (ADR-0032). Brand omitted in the topbar on `/`.
- Existing section routes keep working unchanged: `/goals /stakeholders /glossary /issues /req42/backlog /req42/models /req42/quality /req42/constraints /req42/scope /adrs`.
- Footer title: `Live view · {system_name} wiki dashboard`; sub-line says `wiki read-only`.
- Commit after every task with the attribution line `Co-Authored-By: Claude Fable 5.1 <noreply@anthropic.com>`.

## Review Focus

1. **`dashboard.yaml` missing or unreadable** (fresh clone, bind mount not created) → nothing hidden, home renders, no 500. Test in Task 3.
2. **Docker bind mount of a single file**: a write that replaces the file (temp + rename) changes the inode and the container keeps the stale one; also Docker creates a *directory* if the host file does not exist at `up`. Write in place; `dashboard.sh` creates the file before `compose up`. Test in Task 3 (in-place write keeps inode) and Task 10 (script creates file).
3. **Hidden section is still routable and searchable**; hidden area's section routes still 200. Test in Task 3 and Task 6.
4. **Non-facilitator POST /settings** → 403 and file untouched; **unknown ID in hide list** → warning line, not an error; **unknown ID in POST** → 400, file untouched. Test in Task 3 and Task 8.
5. **Every wiki folder belongs to exactly one section** so no page becomes unreachable from any tile; all A-sections have no folders. Test in Task 1.

---

### Task 0: Branch and baseline

**Files:** none changed.

- [ ] **Step 1: Cut the branch**

```bash
cd /Users/gernotstarke/projects/systems42/meta
git checkout -b three-area-dashboard
```

- [ ] **Step 2: Build the venv if missing and run the whole suite**

```bash
cd _system/apps/dashboard
[ -d .venv ] || { python3 -m venv .venv && .venv/bin/pip install -q --disable-pip-version-check -r requirements.txt; }
for t in tests/test_*.py; do .venv/bin/python "$t" || echo "FAILED: $t"; done
```

Expected: every script prints its `OK:` line, no `FAILED:`. If something fails before any change, stop and report; do not continue on a red baseline.

---

### Task 1: Section catalog module

**Files:**
- Create: `_system/apps/dashboard/catalog.py`
- Modify: `_system/apps/dashboard/Dockerfile` (add `COPY catalog.py .` after `COPY app.py .`)
- Test: `_system/apps/dashboard/tests/test_catalog.py`

**Interfaces:**
- Produces: `AREAS: list[dict]` (keys `key,label,subtitle,href,colors`), `SECTIONS: list[dict]` (keys `id,area,title,folders,href,slug,scope,colors,note`), `AREA_BY_KEY`, `SECTION_BY_ID`, `SECTION_BY_SLUG`, `sections_of(area_key) -> list[dict]`, `section_for_folder(folder) -> dict|None`, `area_for_folder(folder) -> dict|None`, `area_for_path(path) -> dict|None`.
- `scope` is one of `"in"` (has folders, captured), `"out"` (deliberately not captured), `"planned"` (arc42: no folders yet).
- `colors` is a list of 1–2 of `"req" | "arc" | "org"`.

- [ ] **Step 1: Write the failing test**

```python
"""Catalog contract: three areas, eighteen sections from the Systems42
sections diagram, every wiki folder owned by exactly one section. No pytest.

Run from the dashboard dir:
    .venv/bin/python tests/test_catalog.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import catalog  # noqa: E402

WIKI_FOLDERS = [
    "glossary", "goals", "stakeholders", "context", "external-interfaces",
    "data-models", "activity-models", "use-cases", "functional-requirements",
    "quality-requirements", "constraints", "issues",
]


def test_three_areas_in_diagram_order():
    assert [a["key"] for a in catalog.AREAS] == ["requirements", "architecture", "commons"]
    assert [a["href"] for a in catalog.AREAS] == ["/req42", "/arc42", "/commons"]
    for a in catalog.AREAS:
        assert a["subtitle"] and 1 <= len(a["colors"]) <= 2


def test_eighteen_sections_with_diagram_ids():
    ids = [s["id"] for s in catalog.SECTIONS]
    assert ids == ["R1", "R2", "R3", "R4", "R5", "R6",
                   "A1", "A2", "A3", "A4", "A5", "A6",
                   "C1", "C2", "C3", "C4", "C5", "C6"], ids
    assert len(set(ids)) == 18
    for s in catalog.SECTIONS:
        assert s["area"] in catalog.AREA_BY_KEY, s["id"]
        assert s["scope"] in ("in", "out", "planned"), s["id"]
        assert set(s["colors"]) <= {"req", "arc", "org"} and s["colors"], s["id"]


def test_every_wiki_folder_belongs_to_exactly_one_section():
    owners = {}
    for s in catalog.SECTIONS:
        for f in s["folders"]:
            owners.setdefault(f, []).append(s["id"])
    for f in WIKI_FOLDERS:
        assert owners.get(f) and len(owners[f]) == 1, (f, owners.get(f))
    assert set(owners) == set(WIKI_FOLDERS), set(owners) ^ set(WIKI_FOLDERS)


def test_architecture_sections_are_planned_and_empty():
    for s in catalog.sections_of("architecture"):
        assert s["scope"] == "planned" and s["folders"] == [] and s["href"] is None, s["id"]


def test_out_of_scope_sections_have_no_folders_or_route():
    for sid in ("R2", "R5", "R6"):
        s = catalog.SECTION_BY_ID[sid]
        assert s["scope"] == "out" and s["folders"] == [] and s["href"] is None and s["note"]


def test_routes_are_unchanged():
    by_id = catalog.SECTION_BY_ID
    assert by_id["R1"]["href"] == "/goals"
    assert by_id["R3"]["href"] == "/req42/backlog" and by_id["R3"]["slug"] == "backlog"
    assert by_id["R4"]["href"] == "/req42/models" and by_id["R4"]["slug"] == "models"
    assert by_id["C1"]["href"] == "/req42/quality" and by_id["C1"]["slug"] == "quality"
    assert by_id["C2"]["href"] == "/req42/constraints" and by_id["C2"]["slug"] == "constraints"
    assert by_id["C3"]["href"] == "/req42/scope" and by_id["C3"]["slug"] == "scope"
    assert by_id["C4"]["href"] == "/stakeholders"
    assert by_id["C5"]["href"] == "/glossary"
    assert by_id["C6"]["href"] == "/issues"
    assert set(catalog.SECTION_BY_SLUG) == {"backlog", "models", "quality", "constraints", "scope"}


def test_lookups():
    assert catalog.section_for_folder("stakeholders")["id"] == "C4"
    assert catalog.area_for_folder("external-interfaces")["key"] == "commons"
    assert catalog.area_for_folder("nope") is None
    assert catalog.area_for_path("/req42/backlog")["key"] == "requirements"
    assert catalog.area_for_path("/req42/quality")["key"] == "commons"
    assert catalog.area_for_path("/req42")["key"] == "requirements"
    assert catalog.area_for_path("/arc42")["key"] == "architecture"
    assert catalog.area_for_path("/commons")["key"] == "commons"
    assert catalog.area_for_path("/page/glossary/GLO-001-x")["key"] == "commons"
    assert catalog.area_for_path("/functional-requirements/FR-001-x")["key"] == "requirements"
    assert catalog.area_for_path("/graph/glossary")["key"] == "commons"
    assert catalog.area_for_path("/data-model")["key"] == "requirements"
    assert catalog.area_for_path("/") is None
    assert catalog.area_for_path("/adrs") is None
    assert catalog.area_for_path("/help") is None


if __name__ == "__main__":
    test_three_areas_in_diagram_order()
    test_eighteen_sections_with_diagram_ids()
    test_every_wiki_folder_belongs_to_exactly_one_section()
    test_architecture_sections_are_planned_and_empty()
    test_out_of_scope_sections_have_no_folders_or_route()
    test_routes_are_unchanged()
    test_lookups()
    print("OK: catalog")
```

- [ ] **Step 2: Run it to verify it fails**

Run: `.venv/bin/python tests/test_catalog.py`
Expected: `ModuleNotFoundError: No module named 'catalog'`

- [ ] **Step 3: Write `catalog.py`**

```python
"""The Systems42 section catalog: three areas, eighteen sections, following
`systems42-sections-en-v2.svg` (R = req42, A = arc42, C = common). One place
for every label, folder, route and colour the dashboard needs to lay out the
home page, the area pages, breadcrumbs and the area colour bar — replacing the
former REQ42_BLOCKS list and the tile list that used to restate it (ADR-0033).

Colours mean *place*, never action: "req" blue = requirements (problem
space), "arc" green = architecture (solution space), "org" red = organisation
and project. A section drawn with a blend in the diagram lists two colours.

`scope`: "in" = captured in wiki folders · "out" = deliberately not captured
(no route) · "planned" = arc42, no wiki folders yet (ADR-0033 follow-on).
"""
from __future__ import annotations

AREAS: list[dict] = [
    {"key": "requirements", "label": "Requirements", "subtitle": "goals, needs, constraints",
     "href": "/req42", "colors": ["req"]},
    {"key": "architecture", "label": "Architecture", "subtitle": "structure, interfaces, decisions",
     "href": "/arc42", "colors": ["arc"]},
    {"key": "commons", "label": "Commons", "subtitle": "shared by both peaks",
     "href": "/commons", "colors": ["req", "arc"]},
]

_OUT = "Deliberately not captured in this wiki."

SECTIONS: list[dict] = [
    # --- req42 -------------------------------------------------------------
    {"id": "R1", "area": "requirements", "title": "Vision & Goals", "folders": ["goals"],
     "href": "/goals", "slug": None, "scope": "in", "colors": ["org"], "note": ""},
    {"id": "R2", "area": "requirements", "title": "Resources & Staff", "folders": [],
     "href": None, "slug": None, "scope": "out", "colors": ["org"],
     "note": "Project resources — " + _OUT.lower()},
    {"id": "R3", "area": "requirements", "title": "Functional Requirements",
     "folders": ["functional-requirements"], "href": "/req42/backlog", "slug": "backlog",
     "scope": "in", "colors": ["req"],
     "note": "One type, stereotype epic|feature|story; hierarchy via parent: (ADR-0012)."},
    {"id": "R4", "area": "requirements", "title": "Supporting Models",
     "folders": ["use-cases", "activity-models", "data-models"], "href": "/req42/models",
     "slug": "models", "scope": "in", "colors": ["req"], "note": ""},
    {"id": "R5", "area": "requirements", "title": "Team Structure", "folders": [],
     "href": None, "slug": None, "scope": "out", "colors": ["org"],
     "note": "Organisation / team setup — " + _OUT.lower()},
    {"id": "R6", "area": "requirements", "title": "Roadmap", "folders": [],
     "href": None, "slug": None, "scope": "out", "colors": ["org"],
     "note": "Release planning — " + _OUT.lower()},
    # --- arc42 (planned: no content types in the wiki yet) --------------------
    {"id": "A1", "area": "architecture", "title": "Solution Strategy", "folders": [],
     "href": None, "slug": None, "scope": "planned", "colors": ["arc"], "note": ""},
    {"id": "A2", "area": "architecture", "title": "Building Block View", "folders": [],
     "href": None, "slug": None, "scope": "planned", "colors": ["arc"], "note": ""},
    {"id": "A3", "area": "architecture", "title": "Deployment View", "folders": [],
     "href": None, "slug": None, "scope": "planned", "colors": ["arc"], "note": ""},
    {"id": "A4", "area": "architecture", "title": "Runtime View", "folders": [],
     "href": None, "slug": None, "scope": "planned", "colors": ["arc"], "note": ""},
    {"id": "A5", "area": "architecture", "title": "Crosscutting Concepts", "folders": [],
     "href": None, "slug": None, "scope": "planned", "colors": ["arc"], "note": ""},
    {"id": "A6", "area": "architecture", "title": "Architecture Decisions", "folders": [],
     "href": None, "slug": None, "scope": "planned", "colors": ["arc"],
     "note": "Solution decisions about the system under design — not the wiki's own method ADRs."},
    # --- common ------------------------------------------------------------
    {"id": "C1", "area": "commons", "title": "Quality Requirements",
     "folders": ["quality-requirements"], "href": "/req42/quality", "slug": "quality",
     "scope": "in", "colors": ["req"], "note": ""},
    {"id": "C2", "area": "commons", "title": "Constraints", "folders": ["constraints"],
     "href": "/req42/constraints", "slug": "constraints", "scope": "in", "colors": ["req"],
     "note": ""},
    {"id": "C3", "area": "commons", "title": "Scope & Context",
     "folders": ["context", "external-interfaces"], "href": "/req42/scope", "slug": "scope",
     "scope": "in", "colors": ["req", "arc"], "note": ""},
    {"id": "C4", "area": "commons", "title": "Stakeholders", "folders": ["stakeholders"],
     "href": "/stakeholders", "slug": None, "scope": "in", "colors": ["req", "arc"], "note": ""},
    {"id": "C5", "area": "commons", "title": "Domain Terms", "folders": ["glossary"],
     "href": "/glossary", "slug": None, "scope": "in", "colors": ["req"], "note": ""},
    {"id": "C6", "area": "commons", "title": "Risks & Assumptions", "folders": ["issues"],
     "href": "/issues", "slug": None, "scope": "in", "colors": ["org", "arc"],
     "note": "Issues (especially kind: risk) plus [!assumption] markers."},
]

AREA_BY_KEY: dict[str, dict] = {a["key"]: a for a in AREAS}
SECTION_BY_ID: dict[str, dict] = {s["id"]: s for s in SECTIONS}
SECTION_BY_SLUG: dict[str, dict] = {s["slug"]: s for s in SECTIONS if s["slug"]}
_SECTION_BY_FOLDER: dict[str, dict] = {f: s for s in SECTIONS for f in s["folders"]}

# Routes that are not a section href but still belong to an area.
_EXTRA_PATH_PREFIXES: dict[str, str] = {
    "/functional-requirements/": "requirements",   # FR detail pages
    "/data-model": "requirements",                  # R4 projection
    "/graph/glossary": "commons",                   # C5 term network
}


def sections_of(area_key: str) -> list[dict]:
    """The area's sections in diagram order."""
    return [s for s in SECTIONS if s["area"] == area_key]


def section_for_folder(folder: str) -> dict | None:
    return _SECTION_BY_FOLDER.get(folder)


def area_for_folder(folder: str) -> dict | None:
    s = _SECTION_BY_FOLDER.get(folder)
    return AREA_BY_KEY[s["area"]] if s else None


def area_for_path(path: str) -> dict | None:
    """Which area a request path belongs to, for the breadcrumb's area level
    and the colour bar under the topbar. None for home, ADRs, help, search,
    join, who — pages that belong to no cabinet."""
    for a in AREAS:
        if path == a["href"]:
            return a
    if path.startswith("/page/"):
        parts = path.split("/", 3)          # ['', 'page', folder, stem]
        return area_for_folder(parts[2]) if len(parts) > 2 else None
    for prefix, key in _EXTRA_PATH_PREFIXES.items():
        if path.startswith(prefix):
            return AREA_BY_KEY[key]
    # longest href first, so /req42/backlog wins over /req42
    for s in sorted((s for s in SECTIONS if s["href"]), key=lambda s: -len(s["href"])):
        if path == s["href"] or path.startswith(s["href"] + "/") or path.startswith(s["href"] + "?"):
            return AREA_BY_KEY[s["area"]]
    return None
```

- [ ] **Step 4: Add the module to the image**

In `Dockerfile`, after `COPY app.py .` add the line `COPY catalog.py .`.

- [ ] **Step 5: Run the test**

Run: `.venv/bin/python tests/test_catalog.py`
Expected: `OK: catalog`

- [ ] **Step 6: Commit**

```bash
git add catalog.py Dockerfile tests/test_catalog.py
git commit -m "Dashboard: add the Systems42 section catalog (three areas, eighteen sections)

Co-Authored-By: Claude Fable 5.1 <noreply@anthropic.com>"
```

---

### Task 2: Wire the catalog into app.py, keep every existing route green

**Files:**
- Modify: `_system/apps/dashboard/app.py` — `REQ42_BLOCKS` (~line 645), `REQ42_BY_SLUG` (~699), `_block_pages`, `build_req42_blocks`, `req42_view` (~2391), `backlog_view`, `req42_block_view` (~2459), `recent_changes`/`FOLDER_LABELS` untouched.
- Modify: `_system/apps/dashboard/templates/req42_block.html`, `templates/backlog.html` (crumbs and `block.num` → `block.id`).
- Test: existing suite; `tests/test_catalog.py`.

**Interfaces:**
- Consumes: `catalog.SECTIONS`, `catalog.SECTION_BY_SLUG`, `catalog.sections_of`.
- Produces: `REQ42_BY_SLUG = catalog.SECTION_BY_SLUG` (kept under its old name so the many call sites keep working); each section dict carries `num` = its `id` via a compatibility alias so `req42_block.html`'s `{{ block.num }}` still renders. `_block_pages(section)` unchanged signature. `build_req42_blocks` deleted (the `/req42` overview is replaced in Task 6; until then `/req42` renders a temporary plain list).

- [ ] **Step 1: Replace `REQ42_BLOCKS`**

Delete the `REQ42_BLOCKS = [...]` list and `REQ42_BY_SLUG = {...}`. In their place:

```python
import catalog  # the section catalog (ADR-0033); add to the import block at the top

# Compatibility: the /req42/<slug> views and their templates use `block.num`;
# the catalog calls that `id`. Alias once here rather than touching every
# template in this step (Task 6 rewrites them).
for _s in catalog.SECTIONS:
    _s.setdefault("num", _s["id"])
REQ42_BY_SLUG = catalog.SECTION_BY_SLUG
```

- [ ] **Step 2: Repoint `build_req42_blocks` and `req42_view`**

Replace the body of `build_req42_blocks` so it iterates `catalog.SECTIONS` instead of `REQ42_BLOCKS` (same enrichment, same `if b["num"] == "01"` → change to `if b["id"] == "R1"`, and `"05"` → `"R4"`). `req42_view` keeps rendering `req42.html` for now (it is replaced by the area page in Task 6). In `req42.html` nothing refers to `b.num` numerically, so it renders with `R1`… labels — acceptable for the interim commit.

- [ ] **Step 3: grep for leftovers**

Run: `grep -n "REQ42_BLOCKS\|\"01\"\|\"05\"\|'01'\|'05'" app.py templates/*.html`
Expected: no `REQ42_BLOCKS` left; any `"01"`/`"05"` comparisons rewritten to `"R1"`/`"R4"`.

- [ ] **Step 4: Run the suite**

```bash
for t in tests/test_*.py; do .venv/bin/python "$t" || echo "FAILED: $t"; done
```

Expected: no `FAILED:`. `test_home_layout.py` still passes because `index()` is untouched in this task. If `test_populated_render.py` asserts on block numbers `01`–`12` in `/req42`, update those assertions to the diagram IDs (`R1`, `R3`, `R4`, `C1`…) — that page is being retired anyway.

- [ ] **Step 5: Commit**

```bash
git add app.py templates tests
git commit -m "Dashboard: route the req42 block views through the section catalog

Co-Authored-By: Claude Fable 5.1 <noreply@anthropic.com>"
```

---

### Task 3: Visibility configuration: read, validate, write in place

**Files:**
- Modify: `_system/apps/dashboard/app.py` — next to `wiki_config()` (~line 78–100) and a new route near `/reload` (~line 2859).
- Test: `_system/apps/dashboard/tests/test_dashboard_config.py`

**Interfaces:**
- Produces in `app.py`:
  - `DASHBOARD_CONFIG_PATH: Path` from env `DASHBOARD_CONFIG`, default `<repo>/_system/dashboard.yaml` (i.e. `Path(__file__).resolve().parents[2] / "dashboard.yaml"`).
  - `dashboard_config() -> dict` → `{"hidden": list[str], "unknown": list[str]}`; `hidden` holds only valid, de-duplicated area keys / section IDs in catalog order; `unknown` the rejected strings.
  - `is_hidden(key_or_id: str) -> bool` (a section is hidden if its own ID or its area key is in `hidden`).
  - `visible_areas() -> list[dict]`, `visible_sections(area_key) -> list[dict]`.
  - `write_dashboard_config(hidden: list[str]) -> None` — writes the file **in place** (open with `"w"`, never temp+rename) with a comment header.
  - Routes: `GET /settings` → JSON `{"areas": [{key,label,sections:[{id,title}]}], "hidden": [...]}`; `POST /settings` JSON body `{"client_id": str, "hidden": [str]}` → 403 unless facilitator, 400 on unknown entries (`{"error": "unknown", "unknown": [...]}`), else writes, clears `_PARSE_CACHE` and the Jinja cache (same as `/reload`), returns `{"ok": true, "hidden": [...]}`.

- [ ] **Step 1: Write the failing test**

```python
"""Visibility configuration (_system/dashboard.yaml) — the one file the
dashboard writes. Hide list semantics, facilitator-only saving, in-place
writes (a bind-mounted file must keep its inode). No pytest.

Run from the dashboard dir:
    .venv/bin/python tests/test_dashboard_config.py
"""
import json
import os
import sys
import tempfile
from pathlib import Path

WIKI_FOLDERS = [
    "glossary", "goals", "stakeholders", "context", "external-interfaces",
    "data-models", "activity-models", "use-cases", "functional-requirements",
    "quality-requirements", "constraints", "issues",
]

_tmp = Path(tempfile.mkdtemp())
_wiki = _tmp / "wiki"
for _f in WIKI_FOLDERS:
    (_wiki / _f).mkdir(parents=True)
(_tmp / "adr").mkdir()
(_tmp / "sources").mkdir()
_cfg = _tmp / "dashboard.yaml"
os.environ["WIKI_DIR"] = str(_wiki)
os.environ["ADR_DIR"] = str(_tmp / "adr")
os.environ["RAW_SOURCES_DIR"] = str(_tmp / "sources")
os.environ["WIKI_CONFIG"] = str(_tmp / "wiki.yaml")
os.environ["DASHBOARD_CONFIG"] = str(_cfg)
os.environ["DASH_STARTUP_GRACE"] = "3600"
os.environ["DASH_HEARTBEAT_GRACE"] = "3600"

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))  # import app.py

import app  # noqa: E402


def _reset_presence():
    with app._lifecycle_lock:
        app._clients.clear()
        app._leaving.clear()
        app._first_seen.clear()
        app._user_agents.clear()


def _ping(client, cid):
    return client.post("/ping", data=json.dumps({"client_id": cid}),
                       content_type="application/json")


def _post_settings(client, cid, hidden):
    return client.post("/settings", data=json.dumps({"client_id": cid, "hidden": hidden}),
                       content_type="application/json")


def test_missing_file_hides_nothing():
    if _cfg.exists():
        _cfg.unlink()
    cfg = app.dashboard_config()
    assert cfg == {"hidden": [], "unknown": []}, cfg
    assert [a["key"] for a in app.visible_areas()] == ["requirements", "architecture", "commons"]
    assert len(app.visible_sections("commons")) == 6


def test_malformed_file_hides_nothing():
    _cfg.write_text("hidden: {not: [a list", encoding="utf-8")
    assert app.dashboard_config()["hidden"] == []
    _cfg.write_text("hidden: notalist\n", encoding="utf-8")
    assert app.dashboard_config()["hidden"] == []


def test_hide_list_is_validated_normalised_and_ordered():
    _cfg.write_text("hidden: [C6, bogus, architecture, C6, r2]\n", encoding="utf-8")
    cfg = app.dashboard_config()
    assert cfg["hidden"] == ["architecture", "R2", "C6"], cfg   # catalog order, deduped, case-folded IDs
    assert cfg["unknown"] == ["bogus"], cfg
    assert app.is_hidden("C6") and app.is_hidden("A3") and app.is_hidden("architecture")
    assert not app.is_hidden("C1")
    assert [a["key"] for a in app.visible_areas()] == ["requirements", "commons"]
    assert [s["id"] for s in app.visible_sections("requirements")] == ["R1", "R3", "R4", "R5", "R6"]
    assert [s["id"] for s in app.visible_sections("commons")] == ["C1", "C2", "C3", "C4", "C5"]


def test_write_is_in_place_and_round_trips():
    _cfg.write_text("hidden: []\n", encoding="utf-8")
    inode_before = _cfg.stat().st_ino
    app.write_dashboard_config(["C2", "architecture"])
    assert _cfg.stat().st_ino == inode_before, "must rewrite in place (bind-mounted file)"
    text = _cfg.read_text(encoding="utf-8")
    assert text.startswith("#"), text                     # comment header survives a rewrite
    assert app.dashboard_config()["hidden"] == ["architecture", "C2"]
    app.write_dashboard_config([])
    assert app.dashboard_config()["hidden"] == []


def test_get_settings_lists_catalog_and_hidden():
    _cfg.write_text("hidden: [R2]\n", encoding="utf-8")
    r = app.app.test_client().get("/settings")
    assert r.status_code == 200
    data = r.get_json()
    assert [a["key"] for a in data["areas"]] == ["requirements", "architecture", "commons"]
    assert [s["id"] for s in data["areas"][2]["sections"]] == ["C1", "C2", "C3", "C4", "C5", "C6"]
    assert data["hidden"] == ["R2"]


def test_post_settings_is_facilitator_only():
    _reset_presence()
    _cfg.write_text("hidden: []\n", encoding="utf-8")
    c = app.app.test_client()
    _ping(c, "yoda")            # first connected → facilitator
    _ping(c, "padawan")
    r = _post_settings(c, "padawan", ["C1"])
    assert r.status_code == 403, r.status_code
    assert app.dashboard_config()["hidden"] == []
    r = _post_settings(c, "yoda", ["C1", "A2"])
    assert r.status_code == 200 and r.get_json() == {"ok": True, "hidden": ["A2", "C1"]}
    assert app.dashboard_config()["hidden"] == ["A2", "C1"]


def test_post_settings_rejects_unknown_ids_without_writing():
    _reset_presence()
    _cfg.write_text("hidden: [C1]\n", encoding="utf-8")
    c = app.app.test_client()
    _ping(c, "yoda")
    r = _post_settings(c, "yoda", ["C1", "nope"])
    assert r.status_code == 400 and r.get_json()["unknown"] == ["nope"]
    assert _cfg.read_text(encoding="utf-8") == "hidden: [C1]\n"


def test_post_settings_without_body_does_not_500():
    _reset_presence()
    c = app.app.test_client()
    r = c.post("/settings")
    assert r.status_code in (400, 403), r.status_code


if __name__ == "__main__":
    test_missing_file_hides_nothing()
    test_malformed_file_hides_nothing()
    test_hide_list_is_validated_normalised_and_ordered()
    test_write_is_in_place_and_round_trips()
    test_get_settings_lists_catalog_and_hidden()
    test_post_settings_is_facilitator_only()
    test_post_settings_rejects_unknown_ids_without_writing()
    test_post_settings_without_body_does_not_500()
    print("OK: dashboard config")
```

- [ ] **Step 2: Run it to verify it fails**

Run: `.venv/bin/python tests/test_dashboard_config.py`
Expected: `AttributeError: module 'app' has no attribute 'dashboard_config'`

- [ ] **Step 3: Implement config reading and writing** (place after `wiki_config()`)

```python
# Dashboard settings — the ONE file the dashboard writes (ADR-0033). A hide
# list of area keys / section IDs; everything is visible by default. Read per
# call like wiki.yaml (the Configure dialog and hand edits both land on the
# next request); written in place because under Docker it is a bind-mounted
# single file, and a temp-and-rename would swap the inode out from under the
# mount.
_env_dash = os.environ.get("DASHBOARD_CONFIG")
DASHBOARD_CONFIG_PATH = (Path(_env_dash) if _env_dash
                         else Path(__file__).resolve().parents[2] / "dashboard.yaml")

_DASHBOARD_CONFIG_HEADER = """\
# Dashboard settings — written by the dashboard's Configure dialog (facilitator
# only); hand-editable too. Everything is visible unless listed here.
# `hidden` takes area keys (requirements | architecture | commons) and/or
# section IDs (R1-R6, A1-A6, C1-C6) from the Systems42 sections diagram.
"""

_VALID_HIDE_KEYS = [a["key"] for a in catalog.AREAS] + [s["id"] for s in catalog.SECTIONS]


def _normalise_hide_entry(raw) -> str | None:
    """'c6' → 'C6', ' Architecture ' → 'architecture'; None if not in the catalog."""
    s = str(raw or "").strip()
    if not s:
        return None
    if s.lower() in catalog.AREA_BY_KEY:
        return s.lower()
    if s.upper() in catalog.SECTION_BY_ID:
        return s.upper()
    return None


def _validate_hidden(entries) -> tuple[list[str], list[str]]:
    """Split raw entries into (valid in catalog order, unknown as given)."""
    valid, unknown = set(), []
    for raw in entries if isinstance(entries, list) else []:
        key = _normalise_hide_entry(raw)
        if key:
            valid.add(key)
        else:
            unknown.append(str(raw))
    return [k for k in _VALID_HIDE_KEYS if k in valid], unknown


def dashboard_config() -> dict:
    """`hidden`: valid area keys / section IDs, deduped, in catalog order.
    `unknown`: entries that match nothing — reported on the home page, never
    an error. A missing, empty or malformed file hides nothing."""
    try:
        data = yaml.safe_load(DASHBOARD_CONFIG_PATH.read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError):
        data = {}
    if not isinstance(data, dict):
        data = {}
    hidden, unknown = _validate_hidden(data.get("hidden"))
    return {"hidden": hidden, "unknown": unknown}


def is_hidden(key_or_id: str) -> bool:
    hidden = set(dashboard_config()["hidden"])
    if key_or_id in hidden:
        return True
    s = catalog.SECTION_BY_ID.get(key_or_id)
    return bool(s and s["area"] in hidden)


def visible_areas() -> list[dict]:
    return [a for a in catalog.AREAS if not is_hidden(a["key"])]


def visible_sections(area_key: str) -> list[dict]:
    return [s for s in catalog.sections_of(area_key) if not is_hidden(s["id"])]


def write_dashboard_config(hidden: list[str]) -> None:
    """Rewrite the settings file in place (see the note above)."""
    valid, _ = _validate_hidden(list(hidden))
    body = _DASHBOARD_CONFIG_HEADER + yaml.safe_dump(
        {"hidden": valid}, default_flow_style=None, sort_keys=False)
    with open(DASHBOARD_CONFIG_PATH, "w", encoding="utf-8") as fh:
        fh.write(body)
```

- [ ] **Step 4: Add the routes** (after `reload_caches`, before the facilitator block)

```python
@app.route("/settings", methods=["GET"])
def settings_get():
    """The Configure dialog's data: the catalog grouped by area plus the
    current hide list. Open to every viewer (it is the same information the
    home page shows); saving is facilitator-only (POST below)."""
    cfg = dashboard_config()
    return {
        "areas": [{"key": a["key"], "label": a["label"],
                   "sections": [{"id": s["id"], "title": s["title"]}
                                for s in catalog.sections_of(a["key"])]}
                  for a in catalog.AREAS],
        "hidden": cfg["hidden"],
    }


@app.route("/settings", methods=["POST"])
def settings_post():
    """Facilitator-only: replace the hide list and rewrite dashboard.yaml.
    Same self-asserted client_id check as /disconnect-all — the facilitator is
    whoever connected first and is still here. Unknown IDs are a 400 and
    nothing is written; the dialog only ever sends catalog IDs, so a 400 here
    means a stale page or a hand-crafted request."""
    cid = _client_id(request)
    with _lifecycle_lock:
        if cid != _facilitator_client_id():
            abort(403)
    try:
        data = request.get_json(silent=True, force=True) or {}
    except Exception:
        data = {}
    valid, unknown = _validate_hidden(data.get("hidden"))
    if unknown or not isinstance(data.get("hidden"), list):
        return {"error": "unknown", "unknown": unknown}, 400
    write_dashboard_config(valid)
    _PARSE_CACHE.clear()
    if app.jinja_env.cache is not None:
        app.jinja_env.cache.clear()
    return {"ok": True, "hidden": valid}
```

Note: `_client_id`, `_lifecycle_lock`, `_facilitator_client_id` are defined *later* in `app.py` than `/reload`; Python resolves them at call time, so placement is fine. In the "no body" case `_client_id` returns `"anon"` → not facilitator → 403, which the test accepts.

- [ ] **Step 5: Run the test and the suite**

Run: `.venv/bin/python tests/test_dashboard_config.py` → `OK: dashboard config`
Run the whole suite → no `FAILED:`.

- [ ] **Step 6: Commit**

```bash
git add app.py tests/test_dashboard_config.py
git commit -m "Dashboard: hide-list settings in _system/dashboard.yaml, GET/POST /settings (facilitator-only save)

Co-Authored-By: Claude Fable 5.1 <noreply@anthropic.com>"
```

---

### Task 4: Area colour tokens and the colour bar

**Files:**
- Modify: `_system/apps/dashboard/static/style.css` — `:root` (~line 19) and `:root[data-theme="light"]` (~line 66) token blocks; new rules after `.crumbs` (~line 163).
- Modify: `_system/apps/dashboard/app.py` — new context processor next to `inject_identity`.
- Modify: `_system/apps/dashboard/templates/base.html` — insert the bar right after `</header>`.
- Test: `_system/apps/dashboard/tests/test_design_tokens.py` (extend), `tests/test_area_chrome.py` (new).

**Interfaces:**
- Produces: CSS tokens `--area-req`, `--area-arc`, `--area-org` in both themes; classes `.area-bar`, `.area-bar-req`, `.area-bar-arc`, `.area-bar-org`, `.area-bar-2` (two-colour); Jinja context variable `current_area` (an area dict or `None`) from `inject_area()`.

- [ ] **Step 1: Extend `test_design_tokens.py` with a contrast check**

Append before `if __name__ == "__main__":`

```python
def _hex(token, block):
    m = re.search(re.escape(token) + r":\s*(#[0-9a-fA-F]{6})", block)
    assert m, f"{token} missing or not a 6-digit hex"
    return m.group(1)


def _lum(h):
    r, g, b = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4  # noqa: E731
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def _contrast(a, b):
    la, lb = _lum(a), _lum(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


def test_area_tokens_exist_and_pass_aa_on_cards():
    for theme_block in (_block(":root"), _block(':root[data-theme="light"]')):
        card = _hex("--card", theme_block)
        for tok in ("--area-req", "--area-arc", "--area-org"):
            ratio = _contrast(_hex(tok, theme_block), card)
            assert ratio >= 4.5, f"{tok} on --card is {ratio:.2f}:1"
```

and add `test_area_tokens_exist_and_pass_aa_on_cards()` to the `__main__` list.

- [ ] **Step 2: Write `tests/test_area_chrome.py`**

```python
"""The area colour bar under the topbar: present on area and section pages,
absent on home, ADRs and help; hidden areas lose it. No pytest.

Run from the dashboard dir:
    .venv/bin/python tests/test_area_chrome.py
"""
import os
import sys
import tempfile
from pathlib import Path

WIKI_FOLDERS = [
    "glossary", "goals", "stakeholders", "context", "external-interfaces",
    "data-models", "activity-models", "use-cases", "functional-requirements",
    "quality-requirements", "constraints", "issues",
]
_tmp = Path(tempfile.mkdtemp())
_wiki = _tmp / "wiki"
for _f in WIKI_FOLDERS:
    (_wiki / _f).mkdir(parents=True)
(_tmp / "adr").mkdir()
(_tmp / "sources").mkdir()
_cfg = _tmp / "dashboard.yaml"
os.environ["WIKI_DIR"] = str(_wiki)
os.environ["ADR_DIR"] = str(_tmp / "adr")
os.environ["RAW_SOURCES_DIR"] = str(_tmp / "sources")
os.environ["WIKI_CONFIG"] = str(_tmp / "wiki.yaml")
os.environ["DASHBOARD_CONFIG"] = str(_cfg)
os.environ["DASH_STARTUP_GRACE"] = "3600"
os.environ["DASH_HEARTBEAT_GRACE"] = "3600"
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import app  # noqa: E402


def _get(path):
    app._PARSE_CACHE.clear()
    return app.app.test_client().get(path).get_data(as_text=True)


def test_bar_on_section_and_area_pages_only():
    if _cfg.exists():
        _cfg.unlink()
    assert 'class="area-bar area-bar-req"' in _get("/goals")           # R1 is org-coloured, but the BAR is the area's
    assert 'class="area-bar area-bar-req"' in _get("/req42/backlog")
    assert 'class="area-bar area-bar-2 area-bar-req area-bar-arc"' in _get("/stakeholders")
    assert 'class="area-bar area-bar-2 area-bar-req area-bar-arc"' in _get("/commons")
    for path in ("/", "/adrs", "/search", "/join"):
        assert 'class="area-bar' not in _get(path), path


def test_hidden_area_has_no_bar_but_still_renders():
    _cfg.write_text("hidden: [commons]\n", encoding="utf-8")
    body = _get("/stakeholders")
    assert 'class="area-bar' not in body
    assert 'class="mainnav"' in body
    _cfg.unlink()


if __name__ == "__main__":
    test_bar_on_section_and_area_pages_only()
    test_hidden_area_has_no_bar_but_still_renders()
    print("OK: area chrome")
```

- [ ] **Step 3: Run both to verify they fail**

Run: `.venv/bin/python tests/test_design_tokens.py` → fails `--area-req missing`.
Run: `.venv/bin/python tests/test_area_chrome.py` → fails on the first assert.

- [ ] **Step 4: Add tokens**

In `:root` (dark), after `--layer-rest-ink`:
```css
  /* area colours (ADR-0033): place, not action — req blue, arc green, org red */
  --area-req: #7fb3f0;
  --area-arc: #7fd4a0;
  --area-org: #f09a9a;
```
In `:root[data-theme="light"]`, same position:
```css
  --area-req: #1d5fb0;
  --area-arc: #1f7a46;
  --area-org: #b03a3a;
```

- [ ] **Step 5: Add the bar rules** (after the `.crumbs span` rule)

```css
/* Area colour bar (ADR-0033): a 3px line under the topbar on area and section
   pages saying which cabinet you are in. Two-colour for shared cabinets —
   two solid halves, not a gradient (ADR-0025). */
.area-bar { height: 3px; background: var(--line); }
.area-bar-req { background: var(--area-req); }
.area-bar-arc { background: var(--area-arc); }
.area-bar-org { background: var(--area-org); }
.area-bar-2 { display: flex; background: none; }
.area-bar-2::before, .area-bar-2::after { content: ""; flex: 1; }
.area-bar-2.area-bar-req::before { background: var(--area-req); }
.area-bar-2.area-bar-arc::after { background: var(--area-arc); }
.area-bar-2.area-bar-org::before { background: var(--area-org); }
```

- [ ] **Step 6: Context processor and markup**

In `app.py`, after `inject_identity`:

```python
@app.context_processor
def inject_area():
    """The area the current page belongs to (None on home, ADRs, help…), for
    the breadcrumb's area level and the colour bar. A hidden area yields None
    so its bar disappears while its pages stay reachable by URL."""
    if not has_request_context():
        return {"current_area": None}
    area = catalog.area_for_path(request.path)
    if area and is_hidden(area["key"]):
        area = None
    return {"current_area": area}
```

In `base.html`, directly after `</header>`:

```html
  {% if current_area %}
  <div class="area-bar{% if current_area.colors|length == 2 %} area-bar-2{% endif %}{% for c in current_area.colors %} area-bar-{{ c }}{% endfor %}" aria-hidden="true"></div>
  {% endif %}
```

- [ ] **Step 7: Run the two tests and the suite**

Expected: `OK: design tokens`, `OK: area chrome`, no `FAILED:`. (`test_every_template_class_has_a_rule_or_a_reason` is satisfied because `area-bar`, `area-bar-2` have rules and `area-bar-{{ c }}` is Jinja-composed.)

- [ ] **Step 8: Commit**

```bash
git add static/style.css app.py templates/base.html tests/test_design_tokens.py tests/test_area_chrome.py
git commit -m "Dashboard: area colour tokens and the colour bar under the topbar

Co-Authored-By: Claude Fable 5.1 <noreply@anthropic.com>"
```

---

### Task 5: Extract the section tile into a macro and a builder

**Files:**
- Create: `_system/apps/dashboard/templates/_tile.html` (macro `section_tile(t)`).
- Modify: `_system/apps/dashboard/app.py` — move the tile-building code out of `index()` into `build_section_tile(section) -> dict` and `build_section_tiles(area_key) -> list[dict]`; `index()` temporarily calls `build_section_tiles` for all areas so the current home still renders.
- Modify: `_system/apps/dashboard/templates/index.html` — replace the inline tile body with `{{ section_tile(t) }}`.
- Test: existing `tests/test_home_layout.py` (ORDER list updated to the new keys), `tests/test_populated_render.py`.

**Interfaces:**
- Produces: `build_section_tile(section: dict) -> dict` with keys `key` (section id lower-cased, e.g. `r1`), `id`, `label`, `eyebrow` (`"R1 · Vision & Goals"`), `href`, `folders`, `count`, `unit`, `unit_many`, `sub`, `sub_units`, `rows`, `links`, `active`, `scope`, `colors`, `note`, `maturity`, `open_issues`, plus the vision/backlog/models specials (`claim`, `objective_rows`, `epic_rows`, `span`). Tile CSS class becomes `tile-<key>` (`tile-r1`, `tile-c4`…).
- Macro: `{% from "_tile.html" import section_tile %}`; `section_tile(t)` renders the whole `<a class="tile …">`/`<div class="tile …">` including head, count, maturity, rows, empty states, CTAs.

- [ ] **Step 1: Update `test_home_layout.py`'s ORDER to the interim keys** (the test still checks order; the final home layout test replaces this in Task 7)

```python
ORDER = ["tile-r1", "tile-r3", "tile-r4", "tile-a1", "tile-c1", "tile-c2", "tile-c3",
         "tile-c4", "tile-c5", "tile-c6"]
```
and in `test_quality_tile_counts_and_changes_tile_lists_the_page`, replace `tile-quality` with `tile-c1`; keep the rest. Run it → fails (`tile-r1` missing).

- [ ] **Step 2: Write `_tile.html`**

Move the body of the `{% set inner %}…{% endset %}` block and the `<a>/<div>` wrapper from `index.html` into the macro, with these changes:

```jinja
{% from "_empty.html" import empty_state, empty_bootstrap %}
{% from "_maturity.html" import maturity_bar %}
{% from "_macros.html" import plural, noun %}
{# One section tile. `t` is a dict from app.build_section_tile. Used by the
   area pages (and, in the interim, the home page). #}
{% macro section_tile(t) %}
  {% set inner %}
    <div class="tile-head">
      <span class="tile-eyebrow{% for c in t.colors %} eyebrow-{{ c }}{% endfor %}">{{ t.eyebrow }}</span>
      <h2 class="tile-title">{{ t.label }}</h2>
      {% if t.open_issues %}<span class="tile-flag" title="Open issues that point at pages of this type">{{ t.open_issues }} open {{ noun(t.open_issues, 'issue') }}</span>{% endif %}
    </div>
    {% if t.scope == 'out' %}
    <p class="tile-note">{{ t.note }}</p>
    {% elif t.scope == 'planned' %}
    <p class="empty-state empty-state-tight">Not captured yet — arc42 content types are a planned extension.</p>
    {% if t.note %}<p class="tile-note">{{ t.note }}</p>{% endif %}
    {% elif t.id == 'R1' and t.active %}
      … (vision body exactly as in index.html today) …
    {% elif t.id == 'R1' %}
      {{ maturity_bar(t.maturity) }}{{ empty_bootstrap("vision") }}
    {% else %}
      … (count / maturity / backlog rows / rows / empty states exactly as today,
         with `t.key == 'backlog'` → `t.id == 'R3'`, `t.key == 'issues'` → `t.id == 'C6'`,
         and the `adrs` branch deleted) …
    {% endif %}
    {% if t.links %}
    <div class="tile-ctas">{% for l in t.links %}<a class="tile-cta" href="{{ l.href }}">{{ l.label }} →</a>{% endfor %}</div>
    {% elif t.href %}<span class="tile-cta">View details →</span>{% endif %}
  {% endset %}
  {% if t.href and not t.links %}
    <a class="tile tile-link tile-{{ t.key }}{% if t.scope != 'in' %} is-out{% endif %}{% if t.span == 2 %} tile-span-2{% endif %}" href="{{ t.href }}">{{ inner }}</a>
  {% else %}
    <div class="tile tile-{{ t.key }}{% if t.scope != 'in' %} is-out{% endif %}{% if t.span == 2 %} tile-span-2{% endif %}">{{ inner }}</div>
  {% endif %}
{% endmacro %}
```

Add CSS: `.tile-note { color: var(--ink-dim); font-size: var(--step--1); margin: 0; }`, `.tile.is-out { opacity: .72; }`, `.eyebrow-req { color: var(--area-req); } .eyebrow-arc { color: var(--area-arc); } .eyebrow-org { color: var(--area-org); }`. (An eyebrow with two colours takes the first class's colour; both classes get a rule so the token test passes.)

- [ ] **Step 3: Write `build_section_tile` in `app.py`** (replace the tile code inside `index()`)

```python
def _tile_rows_by_relations(pages):
    return sorted(
        ({"title": p.title, "id": p.id, "relations": len(p.link_targets())} for p in pages),
        key=lambda r: (-r["relations"], r["id"]),
    )


def build_section_tile(section: dict) -> dict:
    """The tile payload for one catalog section — the same shape the old
    home-page tiles had, keyed by section ID. Vision (R1), Backlog (R3),
    Supporting Models (R4), Scope (C3), Domain Terms (C5) and Issues (C6)
    keep their special bodies; everything else is a count plus a
    relation-ranked preview."""
    sid = section["id"]
    base = {"key": sid.lower(), "id": sid, "label": section["title"],
            "eyebrow": f"{sid} · {section['title']}", "href": section["href"],
            "folders": section["folders"], "scope": section["scope"],
            "colors": section["colors"], "note": section["note"],
            "links": [], "rows": [], "active": section["scope"] == "in",
            "sub": "", "sub_units": [], "unit": "page", "unit_many": None, "count": 0}
    if section["scope"] != "in":
        base["maturity"] = maturity([])
        base["open_issues"] = 0
        return base
    pages = [p for f in section["folders"] for p in load_folder(f)]
    t = {**base, "count": len(pages), "rows": _tile_rows_by_relations(pages)}
    if sid == "R1":
        t.update(build_vision_tile(load_goals(), title_index()))
        t.update({"key": "r1", "id": "R1", "eyebrow": "R1 · Vision & Goals",
                  "label": "Vision & Goals", "scope": "in", "colors": section["colors"]})
    elif sid == "R3":
        backlog = build_backlog()
        t.update({"count": backlog["total_epics"], "unit": "epic",
                  "sub_units": [{"n": backlog["total_features"], "one": "feature", "many": None},
                                {"n": backlog["total_stories"], "one": "story", "many": "stories"}],
                  "epic_rows": [{"id": e["id"], "title": e["title"], "n_features": e["n_features"],
                                 "n_stories": e["n_stories"]} for e in backlog["epics"]]})
    elif sid == "R4":
        t.update({"unit": "model page",
                  "rows": [{"title": m["title"], "pages": m["relations"]}
                           for m in _supporting_model_entries()]})
    elif sid == "C1":
        t["unit"] = "scenario"
    elif sid == "C2":
        t["unit"] = "constraint"
    elif sid == "C3":
        eifs = load_folder("external-interfaces")
        t.update({"unit": "external interface", "count": len(eifs),
                  "rows": _tile_rows_by_relations(eifs),
                  "sub": "context described" if load_folder("context") else "no context page yet"})
    elif sid == "C4":
        t["unit"] = "persona"
    elif sid == "C5":
        t.update({"unit": "term", "href": None,
                  "links": [{"label": "Table", "href": "/glossary"},
                            {"label": "Term network", "href": "/graph/glossary"}]})
    elif sid == "C6":
        issues = pages
        open_issues = [i for i in issues if i.status not in CLOSED_STATUSES]
        t.update({"count": len(open_issues), "total": len(issues), "unit": "open", "unit_many": "open",
                  "href": "/issues?filter=open" if open_issues else "/issues",
                  "sub": f"{len(issues)} in total",
                  "rows": [{"id": i.id, "title": i.title, "severity": str(i.meta.get("severity") or "")}
                           for i in sorted(open_issues,
                                           key=lambda i: ({"blocker": 0, "major": 1, "minor": 2}
                                                          .get(str(i.meta.get("severity") or ""), 3), i.id))][:5]})
    t["maturity"] = maturity(p.status for p in pages)
    flags = open_issue_counts()
    t["open_issues"] = 0 if sid == "C6" else len(set().union(*(flags.get(f, set()) for f in section["folders"])))
    return t


def build_section_tiles(area_key: str) -> list[dict]:
    return [build_section_tile(s) for s in visible_sections(area_key)]
```

`build_vision_tile` returns `key: "vision"`, `eyebrow: "01 · Business Goals"` and `span: 2`; the `t.update` after it overrides those. Keep `span: 2` so the vision tile stays double-width on the area page.

- [ ] **Step 4: Interim `index()`**

```python
@app.route("/")
def index():
    tiles = [t for a in visible_areas() for t in build_section_tiles(a["key"])]
    join_url = public_url()
    return render_template("index.html", tiles=tiles, status=vault_status(),
                           join_url=join_url, join_qr=qr_svg(join_url))
```

and in `index.html` replace the whole `<section class="tiles">…</section>` with:

```jinja
{% from "_tile.html" import section_tile %}
<section class="tiles">
  {% for t in tiles %}{{ section_tile(t) }}{% endfor %}
</section>
```

Remove the now-unused imports at the top of `index.html` (`empty_state`, `empty_bootstrap`, `empty_adrs`, `plural`); keep `noun` for the status strip and `maturity_legend`.

- [ ] **Step 5: Run the suite**

Expected: `test_home_layout.py` passes with the new ORDER; `test_issue_flags.py`, `test_goal_projection.py`, `test_backlog.py`, `test_populated_render.py` pass (they assert on tile content, not on old keys — if one greps for `tile-vision`/`tile-backlog`/`tile-issues`, update it to `tile-r1`/`tile-r3`/`tile-c6`). No `FAILED:`.

- [ ] **Step 6: Commit**

```bash
git add app.py templates/_tile.html templates/index.html static/style.css tests
git commit -m "Dashboard: extract the section tile into a macro and a catalog-driven builder

Co-Authored-By: Claude Fable 5.1 <noreply@anthropic.com>"
```

---

### Task 6: Area pages `/req42`, `/arc42`, `/commons` and area-aware breadcrumbs

**Files:**
- Create: `_system/apps/dashboard/templates/area.html`
- Delete: `_system/apps/dashboard/templates/req42.html`
- Modify: `_system/apps/dashboard/app.py` — replace `req42_view` with `area_view`; delete `build_req42_blocks`; update `req42_block_view`'s template context.
- Modify crumbs in: `templates/goals.html`, `stakeholders.html`, `glossary.html`, `issues.html`, `backlog.html`, `req42_block.html`, `data_model.html`, `detail.html`, `fr.html`, `graph.html`.
- Modify: `tests/test_empty_vault.py`, `tests/test_populated_render.py` (add `/arc42`, `/commons` to `GET_ROUTES`).
- Test: `_system/apps/dashboard/tests/test_areas.py` (new)

**Interfaces:**
- Produces: route `area_view(area_key)` bound to `/req42`, `/arc42`, `/commons`, rendering `area.html` with `area`, `tiles`, `maturity`, `count`, `needs_mermaid=False`. Hidden area → still 200 (reachable by URL), tiles of its visible sections.
- Breadcrumb convention: `<nav class="crumbs"><a href="/">Home</a> <span>/</span> {% if current_area %}<a href="{{ current_area.href }}">{{ current_area.label }}</a> <span>/</span> {% endif %}…</nav>`. "Overview" becomes "Home" everywhere.

- [ ] **Step 1: Write `tests/test_areas.py`**

```python
"""Area pages (/req42, /arc42, /commons) and area-level breadcrumbs. No pytest.

Run from the dashboard dir:
    .venv/bin/python tests/test_areas.py
"""
import os
import re
import sys
import tempfile
from pathlib import Path

WIKI_FOLDERS = [
    "glossary", "goals", "stakeholders", "context", "external-interfaces",
    "data-models", "activity-models", "use-cases", "functional-requirements",
    "quality-requirements", "constraints", "issues",
]
_tmp = Path(tempfile.mkdtemp())
_wiki = _tmp / "wiki"
for _f in WIKI_FOLDERS:
    (_wiki / _f).mkdir(parents=True)
(_tmp / "adr").mkdir()
(_tmp / "sources").mkdir()
_cfg = _tmp / "dashboard.yaml"
os.environ["WIKI_DIR"] = str(_wiki)
os.environ["ADR_DIR"] = str(_tmp / "adr")
os.environ["RAW_SOURCES_DIR"] = str(_tmp / "sources")
os.environ["WIKI_CONFIG"] = str(_tmp / "wiki.yaml")
os.environ["DASHBOARD_CONFIG"] = str(_cfg)
os.environ["DASH_STARTUP_GRACE"] = "3600"
os.environ["DASH_HEARTBEAT_GRACE"] = "3600"
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import app  # noqa: E402

STK = """---
id: STK-001
type: stakeholder
title: Shop owner
status: draft
created: 2026-10-11
updated: 2026-10-11
sources: []
related: []
tags: [stakeholder]
---

# Shop owner
"""


def _get(path):
    app._PARSE_CACHE.clear()
    r = app.app.test_client().get(path)
    return r.status_code, r.get_data(as_text=True)


def _tiles(body):
    return re.findall(r'class="tile(?: tile-link)? tile-([a-z]\d)', body)


def test_requirements_area_lists_its_sections_in_order():
    if _cfg.exists():
        _cfg.unlink()
    code, body = _get("/req42")
    assert code == 200
    assert _tiles(body) == ["r1", "r2", "r3", "r4", "r5", "r6"], _tiles(body)
    assert "goals, needs, constraints" in body
    assert "req42-block" not in body and "twelve building blocks" not in body


def test_architecture_area_is_visible_and_empty():
    code, body = _get("/arc42")
    assert code == 200
    assert _tiles(body) == ["a1", "a2", "a3", "a4", "a5", "a6"]
    assert body.count("Not captured yet") == 6
    assert 'class="tile-count"' not in body


def test_commons_area_lists_c1_to_c6():
    code, body = _get("/commons")
    assert code == 200
    assert _tiles(body) == ["c1", "c2", "c3", "c4", "c5", "c6"]


def test_hidden_section_drops_tile_but_route_stays():
    _cfg.write_text("hidden: [C4, R2]\n", encoding="utf-8")
    _, body = _get("/commons")
    assert "c4" not in _tiles(body) and "c1" in _tiles(body)
    _, body = _get("/req42")
    assert "r2" not in _tiles(body)
    code, _ = _get("/stakeholders")
    assert code == 200
    _cfg.unlink()


def test_hidden_area_page_still_renders_by_url():
    _cfg.write_text("hidden: [architecture]\n", encoding="utf-8")
    code, body = _get("/arc42")
    assert code == 200 and _tiles(body) == ["a1", "a2", "a3", "a4", "a5", "a6"]
    _cfg.unlink()


def test_breadcrumbs_carry_the_area():
    (_wiki / "stakeholders" / "STK-001-shop-owner.md").write_text(STK, encoding="utf-8")
    try:
        for path, area in (("/stakeholders", "Commons"), ("/goals", "Requirements"),
                           ("/req42/backlog", "Requirements"), ("/req42/quality", "Commons"),
                           ("/glossary", "Commons"), ("/issues", "Commons"),
                           ("/page/stakeholders/STK-001-shop-owner", "Commons")):
            _, body = _get(path)
            crumbs = re.search(r'<nav class="crumbs">(.*?)</nav>', body, re.S)
            assert crumbs, path
            assert '<a href="/">Home</a>' in crumbs.group(1), path
            assert f">{area}</a>" in crumbs.group(1), (path, crumbs.group(1))
            assert "Overview" not in crumbs.group(1), path
    finally:
        (_wiki / "stakeholders" / "STK-001-shop-owner.md").unlink()


def test_unknown_area_404s():
    code, _ = _get("/nope42")
    assert code == 404


if __name__ == "__main__":
    test_requirements_area_lists_its_sections_in_order()
    test_architecture_area_is_visible_and_empty()
    test_commons_area_lists_c1_to_c6()
    test_hidden_section_drops_tile_but_route_stays()
    test_hidden_area_page_still_renders_by_url()
    test_breadcrumbs_carry_the_area()
    test_unknown_area_404s()
    print("OK: areas")
```

- [ ] **Step 2: Run it to verify it fails**

Run: `.venv/bin/python tests/test_areas.py` → fails on `/req42` content (old overview) or `/arc42` 404.

- [ ] **Step 3: Write `area.html`**

```jinja
{% extends "base.html" %}
{% from "_tile.html" import section_tile %}
{% from "_maturity.html" import maturity_bar, maturity_legend %}
{% from "_macros.html" import plural %}
{% block title %}{{ area.label }}{% endblock %}
{% block crumbs %}<nav class="crumbs"><a href="/">Home</a> <span>/</span> {{ area.label }}</nav>{% endblock %}
{% block content %}
<header class="area-head{% for c in area.colors %} area-head-{{ c }}{% endfor %}">
  <h1 class="page-h1">{{ area.label }}</h1>
  <p class="lead">{{ area.subtitle }}{% if count %} · {{ plural(count, 'page') }}{% endif %}</p>
  {{ maturity_bar(maturity) }}
</header>
{{ maturity_legend() }}
<section class="tiles">
  {% for t in tiles %}{{ section_tile(t) }}{% endfor %}
</section>
{% if not tiles %}
<p class="empty-hint">Every section of this area is hidden — open Configure in the menu to show some.</p>
{% endif %}
{% endblock %}
```

CSS (next to the tile rules):
```css
.area-head { padding: 0 0 var(--space-3) var(--space-3); border-left: 3px solid var(--line); margin-bottom: var(--space-3); }
.area-head-req { border-left-color: var(--area-req); }
.area-head-arc { border-left-color: var(--area-arc); }
.area-head-org { border-left-color: var(--area-org); }
```
(With two colours both classes apply; the last one wins. Acceptable for a heading band.)

- [ ] **Step 4: Replace `req42_view` with `area_view`; delete `build_req42_blocks`**

```python
@app.route("/req42", defaults={"area_key": "requirements"})
@app.route("/arc42", defaults={"area_key": "architecture"})
@app.route("/commons", defaults={"area_key": "commons"})
def area_view(area_key):
    """One cabinet of the Systems42 sections diagram: its visible sections as
    tiles (ADR-0033). Reachable by URL even when the area is hidden — hiding
    removes tiles and links, never pages."""
    area = catalog.AREA_BY_KEY.get(area_key) or abort(404)
    tiles = build_section_tiles(area_key)
    pages = [p for t in tiles for f in t["folders"] for p in load_folder(f)]
    return render_template("area.html", area=area, tiles=tiles, count=len(pages),
                           maturity=maturity(p.status for p in pages), needs_mermaid=False)
```

Delete `build_req42_blocks` and `templates/req42.html`. Check `grep -n "build_req42_blocks\|req42.html\|req42-logo-head" app.py templates static/style.css` → remove dead CSS for `.req42-block`, `.req42-h1`, `.req42-num`, `.req42-title`, `.req42-note`, `.req42-claim`, `.req42-diagram`, `.req42-sample`, `.req42-entry`, `.req42-type`, `.req42-all`, `.req42-logo-head` **only if** no other template uses them (`req42_block.html` uses `.req42-num`; keep what is used).

- [ ] **Step 5: Breadcrumbs**

In every listed template replace `<a href="/">Overview</a> <span>/</span> ` with
`<a href="/">Home</a> <span>/</span> {% if current_area %}<a href="{{ current_area.href }}">{{ current_area.label }}</a> <span>/</span> {% endif %}`
and drop any explicit `<a href="/req42">req42</a> <span>/</span>` that followed it (backlog, req42_block, data_model). In `req42_block.html` change `{{ block.num }} {{ block.title }}` to `{{ block.id }} {{ block.title }}`, and the lead paragraph to `{{ block.title }} — section {{ block.id }}.`; in `data_model.html` the static `05 Supporting Models` becomes `<a href="/req42/models">R4 Supporting Models</a>`. Also `search.html`, `join.html`, `who.html`, `adrs.html`: just `Overview` → `Home` (no area).

Remove the `num` alias loop from Task 2 if nothing uses `block.num` any more (`grep -n "\.num\b" templates/*.html`).

- [ ] **Step 6: Route lists in the empty-vault and populated tests**

Add `"/arc42", "/commons"` to `GET_ROUTES` in both `tests/test_empty_vault.py` and `tests/test_populated_render.py`. If `test_populated_render.py` has assertions about `/req42` block labels, point them at `R1`/`Vision & Goals` on `/req42` and at `Quality Requirements` on `/commons`.

- [ ] **Step 7: Run the test and the suite**

Expected: `OK: areas`, no `FAILED:`.

- [ ] **Step 8: Commit**

```bash
git add -A app.py templates static/style.css tests
git commit -m "Dashboard: area pages /req42 /arc42 /commons, breadcrumbs carry the area, req42 overview retired

Co-Authored-By: Claude Fable 5.1 <noreply@anthropic.com>"
```

---

### Task 7: The two-level home page: area tiles, valley, Commons

**Files:**
- Modify: `_system/apps/dashboard/app.py` — `index()`, new `build_area_tile(area) -> dict`, `build_valley() -> dict`.
- Modify: `_system/apps/dashboard/templates/index.html` — new layout.
- Modify: `_system/apps/dashboard/static/style.css` — `.home-grid`, `.area-tile`, `.valley`.
- Test: rewrite `_system/apps/dashboard/tests/test_home_layout.py`.

**Interfaces:**
- `build_area_tile(area)` → `{key,label,subtitle,href,colors,count,maturity,open_issues,sections:[{id,title,href,scope}],planned:bool}`; `planned` is True when every visible section is `planned` (Architecture today).
- `build_valley()` → `{status, changes, open_issues:[{id,title,severity}], open_total, adr_count, warnings:[str]}`; `warnings` carries `"Unknown entry in dashboard.yaml: <x>"` per unknown.
- Template classes: `home-grid`, `area-tile`, `area-tile-<key>`, `area-tile-wide`, `area-sections`, `valley`, `valley-block`, `config-warning`.

- [ ] **Step 1: Rewrite `tests/test_home_layout.py`** (keep the module docstring/harness; replace the tests)

```python
ORDER = ["area-tile-requirements", "valley", "area-tile-architecture", "area-tile-commons"]
NAV = ["Goals", "Stakeholders", "Backlog", "Quality", "Issues"]   # ADR-0032


def _home():
    app._PARSE_CACHE.clear()
    return app.app.test_client().get("/").get_data(as_text=True)


def test_home_shows_two_peaks_the_valley_and_commons_in_order():
    if _cfg.exists():
        _cfg.unlink()
    body = _home()
    positions = [body.index(k) for k in ORDER]
    assert positions == sorted(positions), positions
    for old in ("tile-r1", "tile-c6", "tile-adrs", "tile-changes", "tile-issues", 'class="tiles"'):
        assert old not in body, old
    for sub in ("goals, needs, constraints", "structure, interfaces, decisions", "shared by both peaks"):
        assert sub in body, sub


def test_area_tiles_link_to_area_pages_and_list_sections():
    body = _home()
    assert 'href="/req42"' in body and 'href="/arc42"' in body and 'href="/commons"' in body
    req = body[body.index("area-tile-requirements"):body.index("valley")]
    assert "R1" in req and "R3" in req and "R4" in req and "R2" in req
    com = body[body.index("area-tile-commons"):]
    for sid in ("C1", "C2", "C3", "C4", "C5", "C6"):
        assert sid in com, sid
    arc = body[body.index("area-tile-architecture"):body.index("area-tile-commons")]
    assert "Not captured yet" in arc


def test_valley_carries_status_changes_issues_and_adr_link():
    body = _home()
    valley = body[body.index('class="valley"'):body.index("area-tile-architecture")]
    assert 'class="vault-status"' in valley
    assert "Latest changes" in valley and "Open issues" in valley
    assert 'href="/adrs"' in valley


def test_hidden_area_and_section_leave_home():
    _cfg.write_text("hidden: [architecture, C6]\n", encoding="utf-8")
    body = _home()
    assert "area-tile-architecture" not in body
    com = body[body.index("area-tile-commons"):]
    assert "C6" not in com and "C5" in com
    _cfg.unlink()


def test_unknown_hide_entry_is_a_warning_not_an_error():
    _cfg.write_text("hidden: [bogus]\n", encoding="utf-8")
    body = _home()
    assert 'class="config-warning"' in body and "bogus" in body
    _cfg.unlink()
    assert 'class="config-warning"' not in _home()


def test_every_page_has_the_main_nav():
    c = app.app.test_client()
    for route in ("/", "/glossary", "/issues", "/req42/backlog", "/arc42"):
        body = c.get(route).get_data(as_text=True)
        assert 'class="mainnav"' in body, route
        assert 'id="nav-search"' in body, route


def test_nav_is_short_and_brand_is_not_duplicated_on_home():
    c = app.app.test_client()
    home = c.get("/").get_data(as_text=True)
    sub = c.get("/issues").get_data(as_text=True)
    nav = re.search(r'<nav class="mainnav"[^>]*>(.*?)</nav>', home, re.S).group(1)
    assert re.findall(r">([^<]+)</a>", nav) == NAV, nav
    assert 'class="brand"' not in home and 'class="hero-mark"' in home
    assert 'class="brand"' in sub
    for href in ('href="/req42"', 'href="/arc42"', 'href="/commons"', 'href="/glossary"', 'href="/adrs"'):
        assert href in home, href
    assert "e.key === \"k\"" in home and "e.key === \"/\"" not in home


def test_changes_lists_a_backdated_page_with_relative_time():
    f = _wiki / "quality-requirements" / "QR-001-fast-checkout.md"
    f.write_text(QR, encoding="utf-8")
    os.utime(f, (time.time() - 600, time.time() - 600))
    try:
        body = _home()
        valley = body[body.index('class="valley"'):body.index("area-tile-architecture")]
        assert "QR-001" in valley and "min ago" in valley
    finally:
        f.unlink()
```

Harness additions at the top: `import re`, `_cfg = _tmp / "dashboard.yaml"`, `os.environ["DASHBOARD_CONFIG"] = str(_cfg)`. Keep the `QR` fixture string. Update `__main__` to call the eight tests. (If the old file's relative-time assertion used a different phrase than `min ago`, keep that phrase.)

- [ ] **Step 2: Run to verify it fails** → `area-tile-requirements` not found.

- [ ] **Step 3: Builders in `app.py`**

```python
def build_area_tile(area: dict) -> dict:
    """Home-page tile for one cabinet: count, maturity and open-issue flag
    over its visible, captured sections, plus the section list as links."""
    sections = visible_sections(area["key"])
    folders = [f for s in sections for f in s["folders"]]
    pages = [p for f in folders for p in load_folder(f)]
    flags = open_issue_counts()
    return {
        "key": area["key"], "label": area["label"], "subtitle": area["subtitle"],
        "href": area["href"], "colors": area["colors"],
        "count": len(pages), "maturity": maturity(p.status for p in pages),
        "open_issues": len(set().union(*(flags.get(f, set()) for f in folders if f != "issues"))),
        "sections": [{"id": s["id"], "title": s["title"], "href": s["href"], "scope": s["scope"]}
                     for s in sections],
        "planned": bool(sections) and all(s["scope"] == "planned" for s in sections),
    }


def build_valley() -> dict:
    """What the agent did: the vault's state, what moved last, what is open.
    Sits between the two peaks on the home page (ADR-0033)."""
    issues = load_folder("issues")
    open_issues = sorted((i for i in issues if i.status not in CLOSED_STATUSES),
                         key=lambda i: ({"blocker": 0, "major": 1, "minor": 2}
                                        .get(str(i.meta.get("severity") or ""), 3), i.id))
    cfg = dashboard_config()
    return {
        "status": vault_status(),
        "changes": recent_changes(5),
        "open_issues": [{"id": i.id, "title": i.title,
                         "severity": str(i.meta.get("severity") or "")} for i in open_issues[:5]],
        "open_total": len(open_issues),
        "adr_count": len(load_adrs()),
        "warnings": [f"Unknown entry in dashboard.yaml: {u}" for u in cfg["unknown"]],
    }


@app.route("/")
def index():
    """Home: Requirements and Architecture as two peaks, the valley between
    them showing the agent's work, Commons as the ground both stand on."""
    areas = {a["key"]: build_area_tile(a) for a in visible_areas()}
    join_url = public_url()
    return render_template("index.html", areas=areas, valley=build_valley(),
                           join_url=join_url, join_qr=qr_svg(join_url))
```

- [ ] **Step 4: `index.html`** — keep the `<header class="hero">` block as is; replace everything after it:

```jinja
{% from "_maturity.html" import maturity_bar, maturity_legend %}
{% from "_macros.html" import plural, noun %}
{% from "_empty.html" import empty_state %}

{% for w in valley.warnings %}<p class="config-warning">{{ w }} — see <code>_system/dashboard.yaml</code>.</p>{% endfor %}
{{ maturity_legend() }}

{% macro area_tile(a, wide=False) %}
<a class="area-tile area-tile-{{ a.key }}{% if wide %} area-tile-wide{% endif %}{% for c in a.colors %} area-{{ c }}{% endfor %}" href="{{ a.href }}">
  <div class="tile-head">
    <span class="tile-eyebrow{% for c in a.colors %} eyebrow-{{ c }}{% endfor %}">{{ a.key }}</span>
    <h2 class="tile-title">{{ a.label }}</h2>
    <p class="area-subtitle">{{ a.subtitle }}</p>
    {% if a.open_issues %}<span class="tile-flag" title="Open issues that point at pages of this area">{{ a.open_issues }} open {{ noun(a.open_issues, 'issue') }}</span>{% endif %}
  </div>
  {% if a.planned %}
  <p class="empty-state empty-state-tight">Not captured yet — arc42 content types are a planned extension.</p>
  {% else %}
  <div class="tile-count"><span class="num">{{ a.count }}</span><span class="unit">{{ noun(a.count, 'page') }}</span></div>
  {{ maturity_bar(a.maturity) }}
  {% endif %}
  <ul class="area-sections">
    {% for s in a.sections %}<li class="area-section{% if s.scope != 'in' %} is-out{% endif %}"><code class="ml-id">{{ s.id }}</code> {{ s.title }}</li>{% endfor %}
  </ul>
  <span class="tile-cta">Open {{ a.label }} →</span>
</a>
{% endmacro %}

<section class="home-grid">
  {% if areas.requirements %}{{ area_tile(areas.requirements) }}{% endif %}
  <div class="valley">
    <p class="vault-status">
      <span><strong>{{ valley.status.pages }}</strong> {{ noun(valley.status.pages, 'page') }}</span>
      <span><strong>{{ valley.status.open_issues }}</strong> open {{ noun(valley.status.open_issues, 'issue') }}</span>
      <span><strong>{{ valley.status.sources }}</strong> {{ noun(valley.status.sources, 'source') }} ingested</span>
      <span>last change <strong>{{ valley.status.last_change }}</strong></span>
    </p>
    <div class="valley-block">
      <h2 class="valley-h">Latest changes</h2>
      {% if valley.changes %}
      <ul class="mini-list">
        {% for r in valley.changes %}
        <li><a class="ml-hit" href="{{ r.url }}"><code class="ml-id">{{ r.id }}</code> <span class="ml-title">{{ r.title }}</span> <span class="ml-when">{{ r.when }}</span></a></li>
        {% endfor %}
      </ul>
      {% else %}{{ empty_state("pages") }}{% endif %}
    </div>
    <div class="valley-block">
      <h2 class="valley-h"><a href="{{ '/issues?filter=open' if valley.open_total else '/issues' }}">Open issues</a> <span class="count-pill">{{ valley.open_total }}</span></h2>
      {% if valley.open_issues %}
      <ul class="mini-list">
        {% for i in valley.open_issues %}
        <li><span class="ml-title"><code class="ml-id">{{ i.id }}</code> {{ i.title }}</span>{% if i.severity %}<span class="ml-count">{{ i.severity }}</span>{% endif %}</li>
        {% endfor %}
      </ul>
      {% else %}<p class="empty-state empty-state-tight">No open issues.</p>{% endif %}
    </div>
    <p class="valley-foot"><a href="/adrs">{{ plural(valley.adr_count, 'method decision') }} (ADRs)</a> · <a href="/help">Help</a></p>
  </div>
  {% if areas.architecture %}{{ area_tile(areas.architecture) }}{% endif %}
  {% if areas.commons %}{{ area_tile(areas.commons, wide=True) }}{% endif %}
</section>
```

Note: section links inside an `<a>` tile are *not* anchors (an `<a>` may not nest inside an `<a>`), hence `<li>` text only; the whole tile links to the area page where each section is clickable.

- [ ] **Step 5: CSS**

```css
/* Home: two peaks, the valley between them, Commons as the ground (ADR-0033) */
.home-grid { display: grid; grid-template-columns: minmax(0, 1.2fr) minmax(0, 1fr) minmax(0, 1.2fr); gap: var(--space-4); }
.area-tile { display: flex; flex-direction: column; background: var(--card); border: 1px solid var(--line);
  border-top-width: 3px; border-radius: var(--radius); padding: var(--space-4); color: inherit; text-decoration: none; }
.area-tile:hover, .area-tile:focus-within { border-color: var(--accent); }
.area-req { border-top-color: var(--area-req); }
.area-arc { border-top-color: var(--area-arc); }
.area-org { border-top-color: var(--area-org); }
.area-tile-wide { grid-column: 1 / -1; border-image: linear-gradient(90deg, var(--area-req) 50%, var(--area-arc) 50%) 1; }
.area-subtitle { margin: 0; color: var(--ink-soft); font-size: var(--step--1); }
.area-sections { list-style: none; margin: var(--space-2) 0 0; padding: 0; display: flex; flex-wrap: wrap; gap: var(--space-1) var(--space-3); font-size: var(--step--1); }
.area-section.is-out { color: var(--ink-dim); }
.valley { display: flex; flex-direction: column; gap: var(--space-3); padding: var(--space-4); background: var(--bg-soft); border: 1px solid var(--line); border-radius: var(--radius); }
.valley .vault-status { margin: 0; }
.valley-block { }
.valley-h { font-size: var(--step-0); margin: 0 0 var(--space-1); }
.valley-h a { color: inherit; text-decoration: none; }
.valley-foot { margin: auto 0 0; font-size: var(--step--1); color: var(--ink-dim); }
.config-warning { color: var(--warn); font-size: var(--step--1); margin: 0 0 var(--space-3); }
@media (max-width: 900px) { .home-grid { grid-template-columns: 1fr; } .valley { order: 4; } .area-tile-wide { grid-column: auto; } }
```

**Correction:** `linear-gradient` is forbidden by `test_no_gradients_or_glow`. For the Commons two-colour top edge use a pseudo-element instead:

```css
.area-tile-wide { grid-column: 1 / -1; border-top-width: 1px; position: relative; overflow: hidden; }
.area-tile-wide::before, .area-tile-wide::after { content: ""; position: absolute; top: 0; height: 3px; width: 50%; }
.area-tile-wide::before { left: 0; background: var(--area-req); }
.area-tile-wide::after { right: 0; background: var(--area-arc); }
```
Delete the `.valley-block { }` empty rule (keep the class in markup only if it has a rule — give it `margin: 0`).

- [ ] **Step 6: Run the suite**

Expected: `OK` from `test_home_layout.py`, `test_design_tokens.py` (no gradient, every class ruled), `test_issue_flags.py` (if it reads tile flags from the home page, re-point it to `/commons` or `/req42` — the per-section flags now live on the area pages; area-level flags on home), no `FAILED:`.

- [ ] **Step 7: Commit**

```bash
git add app.py templates/index.html static/style.css tests
git commit -m "Dashboard: two-level home — Requirements and Architecture peaks, the valley, Commons

Co-Authored-By: Claude Fable 5.1 <noreply@anthropic.com>"
```

---

### Task 8: Hamburger menu, Configure dialog, footer

**Files:**
- Modify: `_system/apps/dashboard/templates/base.html` — topbar menu, `<dialog>`, footer; the ping handler sets `document.documentElement.dataset.facilitator`.
- Create: `_system/apps/dashboard/static/settings.js`
- Modify: `_system/apps/dashboard/static/style.css`
- Modify: `tests/test_copy.py` / `tests/test_theme.py` / `tests/test_reload.py` / `tests/test_presence.py` only where they assert the buttons live in the footer (ids are unchanged, so most pass).
- Test: `_system/apps/dashboard/tests/test_menu.py` (new)

**Interfaces:**
- Markup ids kept: `theme-toggle`, `reload-data`, `disconnect-all`, `presence`, `my-nickname`. New: `menu` (`<details class="menu" id="menu">`), `open-settings` (button), `settings-dialog` (`<dialog>`), `settings-form`, `settings-save`, `settings-note`.
- `settings.js` reads `GET /settings`, builds checkboxes, enables Save only when `document.documentElement.dataset.facilitator === "1"`, posts `{client_id, hidden}` to `/settings` and reloads on 200. `client_id` is read from `sessionStorage["etsu-client-id"]` (same key base.html uses).

- [ ] **Step 1: Write `tests/test_menu.py`**

```python
"""Hamburger menu and footer contract (ADR-0033). No pytest.

Run from the dashboard dir:
    .venv/bin/python tests/test_menu.py
"""
import os
import re
import sys
import tempfile
from pathlib import Path

WIKI_FOLDERS = [
    "glossary", "goals", "stakeholders", "context", "external-interfaces",
    "data-models", "activity-models", "use-cases", "functional-requirements",
    "quality-requirements", "constraints", "issues",
]
_tmp = Path(tempfile.mkdtemp())
_wiki = _tmp / "wiki"
for _f in WIKI_FOLDERS:
    (_wiki / _f).mkdir(parents=True)
(_tmp / "adr").mkdir()
(_tmp / "sources").mkdir()
os.environ["WIKI_DIR"] = str(_wiki)
os.environ["ADR_DIR"] = str(_tmp / "adr")
os.environ["RAW_SOURCES_DIR"] = str(_tmp / "sources")
os.environ["WIKI_CONFIG"] = str(_tmp / "wiki.yaml")
os.environ["DASHBOARD_CONFIG"] = str(_tmp / "dashboard.yaml")
os.environ["DASH_STARTUP_GRACE"] = "3600"
os.environ["DASH_HEARTBEAT_GRACE"] = "3600"
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import app  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
MENU_ORDER = ["open-settings", "theme-toggle", 'href="/who"', 'href="/help"', "reload-data", "disconnect-all"]


def _get(path):
    return app.app.test_client().get(path).get_data(as_text=True)


def test_menu_on_every_page_in_order():
    for path in ("/", "/issues", "/req42", "/help", "/who"):
        body = _get(path)
        menu = re.search(r'<details class="menu"[^>]*>(.*?)</details>', body, re.S)
        assert menu, path
        pos = [menu.group(1).index(k) for k in MENU_ORDER]
        assert pos == sorted(pos), (path, pos)
        assert 'id="disconnect-all" hidden' in menu.group(1) or 'hidden id="disconnect-all"' in menu.group(1), path


def test_footer_lost_its_buttons_and_says_wiki_dashboard():
    body = _get("/issues")
    foot = re.search(r'<footer class="foot">(.*?)</footer>', body, re.S).group(1)
    assert "<button" not in foot, foot
    assert "wiki dashboard" in foot and "requirements wiki" not in foot
    assert "wiki read-only" in foot
    for href in ('href="/req42"', 'href="/arc42"', 'href="/commons"', 'href="/glossary"',
                 'href="/adrs"', 'href="/help"'):
        assert href in foot, href


def test_settings_dialog_and_script_are_wired():
    body = _get("/")
    assert '<dialog id="settings-dialog"' in body
    assert 'id="settings-form"' in body and 'id="settings-save"' in body
    assert "settings.js" in body
    js = (ROOT / "static" / "settings.js").read_text(encoding="utf-8")
    assert '"/settings"' in js and "etsu-client-id" in js and "dataset.facilitator" in js
    base = (ROOT / "templates" / "base.html").read_text(encoding="utf-8")
    assert "dataset.facilitator" in base


if __name__ == "__main__":
    test_menu_on_every_page_in_order()
    test_footer_lost_its_buttons_and_says_wiki_dashboard()
    test_settings_dialog_and_script_are_wired()
    print("OK: menu")
```

(`/help` exists only after Task 9; until then run this test with `/help` removed from the loop and add it back in Task 9.)

- [ ] **Step 2: Run to verify it fails** → no `<details class="menu"`.

- [ ] **Step 3: Topbar menu in `base.html`** — after the `<span class="my-nickname">…</span>`:

```html
    <details class="menu" id="menu">
      <summary class="menu-btn" aria-label="Menu" title="Menu"><span class="menu-bars" aria-hidden="true"></span></summary>
      <ul class="menu-list" role="menu">
        <li><button type="button" class="menu-item" id="open-settings" role="menuitem">Configure…</button></li>
        <li><button type="button" class="menu-item theme-toggle" id="theme-toggle" role="menuitem"><span class="theme-toggle-label">Light theme</span></button></li>
        <li><a class="menu-item" href="/who" role="menuitem">Who's here</a></li>
        <li><a class="menu-item" href="/help" role="menuitem">Help</a></li>
        <li><button type="button" class="menu-item reload-data" id="reload-data" role="menuitem" title="Re-read the wiki from disk and refresh this page">Reload</button></li>
        <li><button type="button" class="menu-item disconnect-all" id="disconnect-all" role="menuitem" hidden>Disconnect all</button></li>
      </ul>
    </details>
```

Dialog, placed right after `</main>`:

```html
  <dialog id="settings-dialog" class="settings-dialog" aria-labelledby="settings-title">
    <form id="settings-form" method="dialog">
      <h2 id="settings-title">Configure the dashboard</h2>
      <p class="settings-lead">Untick an area or a section to hide it from the home page, the area pages and the nav. Hidden pages stay reachable by URL and in search.</p>
      <div id="settings-groups" class="settings-groups"></div>
      <p id="settings-note" class="settings-note" hidden>Only the facilitator (Yoda) can change this. Edit <code>_system/dashboard.yaml</code> by hand otherwise.</p>
      <div class="settings-actions">
        <button type="button" class="btn" id="settings-cancel">Cancel</button>
        <button type="submit" class="btn btn-primary" id="settings-save" disabled>Save</button>
      </div>
    </form>
  </dialog>
  <script src="{{ static_url('settings.js') }}" defer></script>
```

Footer: delete the `Who's here`, `disconnect-all`, `reload-data`, `theme-toggle` elements from `.foot-line`; keep `.presence`. Title → `Live view · {{ system_name }} wiki dashboard`. Sub-line → `Data last refreshed: {{ refreshed_at }} · wiki read-only · Karpathy LLM-wiki · <a href="/req42">Requirements</a> · <a href="/arc42">Architecture</a> · <a href="/commons">Commons</a> · <a href="/glossary">Glossary</a> · <a href="/adrs">ADRs</a> · <a href="/help">Help</a> ·` then the stack badge as before.

In the ping handler, next to `if (disconnectBtn) { disconnectBtn.hidden = !d.is_facilitator; }` add:
`document.documentElement.dataset.facilitator = d.is_facilitator ? "1" : "0";`

Menu behaviour script (inline, after the theme script): close on Escape and on outside click:

```js
  (function () {
    var menu = document.getElementById("menu");
    if (!menu) { return; }
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") { menu.removeAttribute("open"); } });
    document.addEventListener("click", function (e) { if (!menu.contains(e.target)) { menu.removeAttribute("open"); } });
  })();
```

- [ ] **Step 4: `static/settings.js`**

```js
// Configure dialog: the hide list behind _system/dashboard.yaml (ADR-0033).
// Everyone can look; only the facilitator (the tab base.html's ping marked
// data-facilitator="1") can save. Posts the same client_id the heartbeat uses.
(function () {
  var dlg = document.getElementById("settings-dialog");
  var openBtn = document.getElementById("open-settings");
  if (!dlg || !openBtn || typeof dlg.showModal !== "function") { return; }
  var groups = document.getElementById("settings-groups");
  var form = document.getElementById("settings-form");
  var save = document.getElementById("settings-save");
  var note = document.getElementById("settings-note");
  var cancel = document.getElementById("settings-cancel");

  function clientId() {
    try { return sessionStorage.getItem("etsu-client-id") || ""; } catch (e) { return ""; }
  }
  function facilitator() { return document.documentElement.dataset.facilitator === "1"; }

  function render(data) {
    var hidden = {};
    data.hidden.forEach(function (k) { hidden[k] = true; });
    groups.innerHTML = "";
    data.areas.forEach(function (a) {
      var fs = document.createElement("fieldset");
      fs.className = "settings-group";
      var lg = document.createElement("label");
      lg.className = "settings-area";
      lg.innerHTML = '<input type="checkbox" name="area" value="' + a.key + '"' + (hidden[a.key] ? "" : " checked") + "> <strong>" + a.label + "</strong>";
      fs.appendChild(lg);
      a.sections.forEach(function (s) {
        var l = document.createElement("label");
        l.className = "settings-section";
        l.innerHTML = '<input type="checkbox" name="section" value="' + s.id + '"' + (hidden[s.id] ? "" : " checked") + "> <code>" + s.id + "</code> " + s.title;
        fs.appendChild(l);
      });
      groups.appendChild(fs);
    });
    var can = facilitator();
    save.disabled = !can;
    note.hidden = can;
    groups.querySelectorAll("input").forEach(function (i) { i.disabled = !can; });
  }

  openBtn.addEventListener("click", function () {
    document.getElementById("menu").removeAttribute("open");
    fetch("/settings").then(function (r) { return r.json(); }).then(function (data) {
      render(data);
      dlg.showModal();
    }).catch(function () { window.alert("Could not load the settings."); });
  });
  cancel.addEventListener("click", function () { dlg.close(); });

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var hidden = [];
    groups.querySelectorAll("input").forEach(function (i) { if (!i.checked) { hidden.push(i.value); } });
    save.disabled = true;
    save.textContent = "Saving…";
    fetch("/settings", { method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ client_id: clientId(), hidden: hidden }) })
      .then(function (r) { if (!r.ok) { throw new Error(r.status); } window.location.reload(); })
      .catch(function (err) {
        save.disabled = false; save.textContent = "Save";
        window.alert(String(err.message) === "403" ? "Only the facilitator can save." : "Could not save the settings.");
      });
  });
})();
```

- [ ] **Step 5: CSS** (next to the topbar rules)

```css
/* Hamburger menu (ADR-0033): collects the chrome controls the footer used to hold */
.menu { position: relative; }
.menu-btn { list-style: none; cursor: pointer; display: inline-flex; align-items: center; justify-content: center;
  width: 2rem; height: 2rem; border-radius: 6px; color: var(--ink-soft); }
.menu-btn::-webkit-details-marker { display: none; }
.menu-btn:hover, .menu[open] .menu-btn { color: var(--ink); background: var(--chip-bg); }
.menu-bars { position: relative; width: 1rem; height: 2px; background: currentColor; }
.menu-bars::before, .menu-bars::after { content: ""; position: absolute; left: 0; width: 1rem; height: 2px; background: currentColor; }
.menu-bars::before { top: -5px; } .menu-bars::after { top: 5px; }
.menu-list { position: absolute; right: 0; top: calc(100% + 4px); min-width: 12rem; margin: 0; padding: var(--space-1);
  list-style: none; background: var(--card); border: 1px solid var(--line); border-radius: var(--radius); z-index: 20; }
.menu-item { display: block; width: 100%; text-align: left; padding: var(--space-1) var(--space-2); border: 0; border-radius: 6px;
  background: none; color: var(--ink); font: inherit; font-size: var(--step--1); text-decoration: none; cursor: pointer; }
.menu-item:hover { background: var(--chip-bg); }
.menu-item[hidden] { display: none; }

/* Configure dialog */
.settings-dialog { background: var(--card); color: var(--ink); border: 1px solid var(--line); border-radius: var(--radius);
  padding: var(--space-4); width: min(36rem, 92vw); }
.settings-dialog::backdrop { background: rgba(0,0,0,.5); }
.settings-lead { color: var(--ink-soft); font-size: var(--step--1); }
.settings-groups { display: grid; gap: var(--space-3); }
.settings-group { border: 1px solid var(--line); border-radius: var(--radius); padding: var(--space-2) var(--space-3); margin: 0; }
.settings-area { display: block; margin-bottom: var(--space-1); }
.settings-section { display: block; padding-left: var(--space-4); font-size: var(--step--1); }
.settings-note { color: var(--warn); font-size: var(--step--1); }
.settings-actions { display: flex; justify-content: flex-end; gap: var(--space-2); margin-top: var(--space-3); }
```

Reuse existing `.btn`/`.btn-primary` if `style.css` defines them (`grep -n "^\.btn" static/style.css`); otherwise define `.btn { padding: var(--space-1) var(--space-3); border: 1px solid var(--line); border-radius: 6px; background: var(--card-2); color: var(--ink); font: inherit; cursor: pointer; } .btn-primary { background: var(--accent); color: var(--on-accent); border-color: var(--accent); } .btn:disabled { opacity: .5; cursor: default; }`. Delete footer button rules that are now unused (`.whos-here`, `.theme-toggle`, `.reload-data`, `.disconnect-all` — check they are not referenced elsewhere first; the test `test_every_template_class_has_a_rule_or_a_reason` only checks the reverse direction, so leftover CSS is harmless but untidy).

- [ ] **Step 6: Fix tests that asserted footer placement**

Run the suite. For any failure in `test_theme.py`, `test_reload.py`, `test_presence.py`, `test_copy.py` that looks for the button *inside the footer* or for the old footer title, update the assertion to the menu / new copy — the behaviour under test (ids, JS handlers, copy rules) is unchanged.

- [ ] **Step 7: Run `test_menu.py` and the suite** → `OK: menu`, no `FAILED:`.

- [ ] **Step 8: Commit**

```bash
git add templates/base.html static/settings.js static/style.css tests
git commit -m "Dashboard: hamburger menu, Configure dialog (facilitator-only save), footer reduced to text and links

Co-Authored-By: Claude Fable 5.1 <noreply@anthropic.com>"
```

---

### Task 9: Help page

**Files:**
- Create: `_system/apps/dashboard/help.md`
- Create: `_system/apps/dashboard/static/systems42-sections.svg` (copy of `/Users/gernotstarke/Library/CloudStorage/Dropbox/systems42-shared/diagrams/systems42-sections-en-v2.svg` — the Bash tool may be denied access to that path; if so, ask the human to copy it with `! cp "<path>" _system/apps/dashboard/static/systems42-sections.svg`).
- Create: `_system/apps/dashboard/templates/help.html`
- Modify: `_system/apps/dashboard/app.py` (route `/help`), `Dockerfile` (`COPY help.md .`), `tests/test_empty_vault.py` + `tests/test_populated_render.py` (`"/help"` in `GET_ROUTES`), `tests/test_menu.py` (add `/help` back to the loop).
- Test: `_system/apps/dashboard/tests/test_help.py`

- [ ] **Step 1: Write `tests/test_help.py`**

```python
"""The /help page: rendered from help.md, embeds the sections diagram. No pytest.

Run from the dashboard dir:
    .venv/bin/python tests/test_help.py
"""
import os
import sys
import tempfile
from pathlib import Path

_tmp = Path(tempfile.mkdtemp())
(_tmp / "wiki").mkdir(); (_tmp / "adr").mkdir(); (_tmp / "sources").mkdir()
os.environ["WIKI_DIR"] = str(_tmp / "wiki")
os.environ["ADR_DIR"] = str(_tmp / "adr")
os.environ["RAW_SOURCES_DIR"] = str(_tmp / "sources")
os.environ["WIKI_CONFIG"] = str(_tmp / "wiki.yaml")
os.environ["DASHBOARD_CONFIG"] = str(_tmp / "dashboard.yaml")
os.environ["DASH_STARTUP_GRACE"] = "3600"
os.environ["DASH_HEARTBEAT_GRACE"] = "3600"
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import app  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def test_help_renders_both_parts_and_the_diagram():
    r = app.app.test_client().get("/help")
    assert r.status_code == 200
    body = r.get_data(as_text=True)
    assert "Reading this dashboard" in body and "The Systems42 model in brief" in body
    assert "systems42-sections.svg" in body
    for word in ("Configure", "facilitator", "Maturity", "valley", "Commons", "req42", "arc42"):
        assert word in body, word
    assert (ROOT / "static" / "systems42-sections.svg").stat().st_size > 1000
    assert "docs/GETTING-STARTED.md" in body


if __name__ == "__main__":
    test_help_renders_both_parts_and_the_diagram()
    print("OK: help")
```

- [ ] **Step 2: Run → 404.**

- [ ] **Step 3: Copy the diagram, write `help.md`**

```bash
cp "/Users/gernotstarke/Library/CloudStorage/Dropbox/systems42-shared/diagrams/systems42-sections-en-v2.svg" static/systems42-sections.svg
```

`help.md` (the `{{DIAGRAM}}` token is replaced by the route with the `<img>`):

```markdown
# Help

## Reading this dashboard

**Three areas, two levels.** The home page shows **Requirements** and
**Architecture** as two peaks and **Commons** as the ground both stand on.
Between the peaks sits the *valley*: what the agent did — the vault's state,
the latest changes, the open issues, and the wiki's own method decisions
(ADRs). Click an area to open its page; each page shows that cabinet's
sections as tiles; a tile opens the section's list; a list opens the page.

**Tiles.** Each tile carries its section ID (R1…R6, A1…A6, C1…C6), a count, a
**Maturity** bar (draft → review → accepted → deprecated) and, where open
issues point at pages of that section, a flag with their number.

**Colours mean place, not action.** Blue is requirements (problem space),
green is architecture (solution space), red is organisation and project. A
section shared by two areas shows two colours. The thin bar under the top
row tells you which area you are in.

**Nav and search.** The five sections a workshop keeps returning to stay in
the top row. ⌘K (Ctrl K) jumps to search.

**Menu (≡).** *Configure* opens the visibility dialog; *Theme* switches
light/dark for this browser; *Who's here* lists connected clients; *Reload*
re-reads the wiki from disk; *Disconnect all* (facilitator only) ends the
session for everyone.

**Configure.** Untick an area or a section to hide it from the home page,
the area pages and the nav. Hidden pages stay reachable by URL and in search.
Only the **facilitator** — the first connected client, "Yoda" — can save; the
dialog writes `_system/dashboard.yaml`, which you can also edit by hand. It is
the only file the dashboard ever writes; the wiki itself is read-only here.

## The Systems42 model in brief

{{DIAGRAM}}

**req42** (R1–R6) holds the requirements side: Vision & Goals, Functional
Requirements and Supporting Models are captured here; Resources, Team and
Roadmap are deliberately left to the organisation.

**arc42** (A1–A6) holds the architecture side: Solution Strategy, Building
Block, Deployment and Runtime views, Crosscutting Concepts and Architecture
Decisions. The content types are a planned extension; the cabinet is shown so
the shape is already visible.

**Commons** (C1–C6) are the sections both sides depend on: Quality
Requirements, Constraints, Scope & Context, Stakeholders, Domain Terms and
Risks & Assumptions.

For the full method see `docs/GETTING-STARTED.md` and `docs/req42/` in the
repository.
```

- [ ] **Step 4: Route and template**

```python
HELP_PATH = Path(__file__).resolve().parent / "help.md"


@app.route("/help")
def help_view():
    """Dashboard help, rendered from help.md: how to read the page, and the
    Systems42 model in brief with the sections diagram (ADR-0033)."""
    try:
        text = HELP_PATH.read_text(encoding="utf-8")
    except OSError:
        text = "# Help\n\nhelp.md is missing from the image."
    img = (f'<figure class="help-diagram plate"><img src="{static_url("systems42-sections.svg")}" '
           f'alt="Systems42 sections: req42, arc42 and Common" width="660" height="608"></figure>')
    html = md.markdown(text.replace("{{DIAGRAM}}", img), extensions=["extra", "sane_lists"])
    return render_template("help.html", html=html)
```

`templates/help.html`:
```jinja
{% extends "base.html" %}
{% block title %}Help{% endblock %}
{% block crumbs %}<nav class="crumbs"><a href="/">Home</a> <span>/</span> Help</nav>{% endblock %}
{% block content %}
<article class="prose help-prose">{{ html | safe }}</article>
{% endblock %}
```

CSS: `.help-prose { max-width: 46rem; } .help-diagram { margin: var(--space-3) 0; padding: var(--space-3); background: var(--plate); border-radius: var(--radius); } .help-diagram img { display: block; width: 100%; height: auto; max-width: 660px; }` — check whether `.prose` and `.plate` exist (`grep -n "^\.prose\|^\.plate" static/style.css`); if not, drop `plate` from the class list.

Add `COPY help.md .` to the Dockerfile after `COPY catalog.py .`.

- [ ] **Step 5: Route lists and menu test** — add `"/help"` to `GET_ROUTES` in `test_empty_vault.py` and `test_populated_render.py`; restore `/help` in `test_menu.py`'s loop.

- [ ] **Step 6: Run `test_help.py` and the suite** → `OK: help`, no `FAILED:`.

- [ ] **Step 7: Commit**

```bash
git add help.md static/systems42-sections.svg templates/help.html app.py Dockerfile static/style.css tests
git commit -m "Dashboard: /help page from help.md with the Systems42 sections diagram

Co-Authored-By: Claude Fable 5.1 <noreply@anthropic.com>"
```

---

### Task 10: Mounts, scripts and the product/project split

**Files:**
- Modify: `dashboard.sh` (export `DASHBOARD_CONFIG`, create the file before `up`/`rebuild`/`local`)
- Modify: `_system/apps/dashboard/compose.yaml` (rw mount + env)
- Create: `_system/dashboard.yaml` (this repo's own, empty hide list)
- Modify: `_system/scripts/new-project.sh` (`write_dashboard_yaml`, called from `cmd_new` after `write_wiki_yaml`)
- Modify: `_system/scripts/test-new-project.sh`
- Modify: `.gitignore` only if it would otherwise ignore `_system/dashboard.yaml` (check: `git check-ignore -v _system/dashboard.yaml`).

- [ ] **Step 1: Extend `test-new-project.sh`** — after the `wiki.yaml` checks:

```bash
[ -f "$TARGET/_system/dashboard.yaml" ]; check $? "dashboard.yaml created on new"
grep -q '^hidden: \[\]' "$TARGET/_system/dashboard.yaml"; check $? "dashboard.yaml starts with nothing hidden"
```
and in the `sync` section (find the existing `echo "== sync"`):
```bash
printf 'hidden: [C6]\n' > "$TARGET/_system/dashboard.yaml"
"$SCRIPT" sync "$TARGET" >"$TMP/sync.out" 2>&1 || { cat "$TMP/sync.out"; echo "sync failed"; exit 1; }
grep -q '^hidden: \[C6\]' "$TARGET/_system/dashboard.yaml"; check $? "sync leaves dashboard.yaml alone"
```
(If the sync section already runs `sync` once, place the `printf` before that call and the `grep` after it instead of calling sync twice.)

Run: `_system/scripts/test-new-project.sh` → the two new checks fail.

- [ ] **Step 2: `new-project.sh`**

```bash
write_dashboard_yaml() {  # write_dashboard_yaml <target>
  cat > "$1/_system/dashboard.yaml" <<'EOF'
# Dashboard settings — written by the dashboard's Configure dialog (facilitator
# only); hand-editable too. Everything is visible unless listed here.
# `hidden` takes area keys (requirements | architecture | commons) and/or
# section IDs (R1-R6, A1-A6, C1-C6) from the Systems42 sections diagram.
hidden: []
EOF
}
```
Call `write_dashboard_yaml "$target"` right after `write_wiki_yaml` in `cmd_new`. `cmd_sync` needs nothing: `_system/dashboard.yaml` is not under any mirrored directory.

- [ ] **Step 3: This repo's own file** — create `_system/dashboard.yaml` with the same content (`hidden: []`).

- [ ] **Step 4: `dashboard.sh`** — after `export CONFIG_FILE=…`:

```bash
export DASHBOARD_CONFIG="$ROOT/_system/dashboard.yaml"
# Docker bind-mounts this single file; if it is missing at `up`, Docker would
# create a *directory* in its place. Make sure it exists first.
[ -f "$DASHBOARD_CONFIG" ] || printf 'hidden: []\n' > "$DASHBOARD_CONFIG"
```
In the `local)` branch add `DASHBOARD_CONFIG` to the `export` list.

- [ ] **Step 5: `compose.yaml`**

Environment: add `DASHBOARD_CONFIG: "/config/dashboard.yaml"`.
Volumes: add
```yaml
      # Dashboard settings — the ONE read-write mount: the Configure dialog
      # rewrites this file in place (ADR-0033).
      - "${DASHBOARD_CONFIG:-../../dashboard.yaml}:/config/dashboard.yaml"
```
Also update the README's compose line in the file-list (`compose.yaml  service def, mounts …`) to mention the rw settings mount.

- [ ] **Step 6: Verify**

```bash
_system/scripts/test-new-project.sh        # all checks pass
bash -n dashboard.sh && docker compose -f _system/apps/dashboard/compose.yaml config >/dev/null   # if docker is available
```
Optional manual check if Docker runs: `./dashboard.sh up`, open Configure as the first tab, hide `R2`, confirm `_system/dashboard.yaml` on the host now lists `R2` and the home page dropped it; `./dashboard.sh down`.

- [ ] **Step 7: Commit**

```bash
git add dashboard.sh _system/apps/dashboard/compose.yaml _system/apps/dashboard/README.md _system/dashboard.yaml _system/scripts/new-project.sh _system/scripts/test-new-project.sh
git commit -m "Dashboard settings file: rw mount, created by dashboard.sh and make new, untouched by sync

Co-Authored-By: Claude Fable 5.1 <noreply@anthropic.com>"
```

---

### Task 11: Records: ADR-0033, index, log, changelog, docs

**Files:**
- Create: `_system/adr/0033-dashboard-three-areas-two-levels-hide-list.md`
- Modify: `_system/index.md` (ADR section), `_system/log.md` (append), `CHANGELOG.md`, `_system/apps/dashboard/README.md` (home/area/menu/config/help), `docs/GETTING-STARTED.md` (menu, Configure, `_system/dashboard.yaml`), `tests/test_adr_metadata.py` only if it pins the ADR count.

- [ ] **Step 1: Write the ADR** (same shape as ADR-0032)

```markdown
# ADR-0033: The dashboard follows the Systems42 sections diagram — three areas, two levels, a hide list the dashboard itself writes

- **Status:** accepted; amends points 1 and 9 of [[0025-dashboard-req42-home-and-visual-identity|ADR-0025]] and the "read-only" statement of [[0022-dashboard-self-shutdown-lifecycle|ADR-0022]]; leaves [[0032-dashboard-short-nav-and-command-k-search|ADR-0032]] intact
- **Date:** 2026-10-11

## Context

Systems42 covers requirements (req42), architecture (arc42) and a Common layer
of sections both use. The dashboard showed only the req42 side, as eleven home
tiles in req42 block order (ADR-0025), and told a different story from the
published sections diagram, which moves Stakeholders, Scope, Quality,
Constraints, Domain Terms and Risks into a Common cabinet (R1–R6, A1–A6,
C1–C6). Small projects also need to reduce what the dashboard shows, and the
footer had accumulated four controls.

## Decision

1. **One section catalog** (`catalog.py`) with three areas and eighteen
   sections from the diagram replaces `REQ42_BLOCKS` and the home tile list.
   Method ADRs under `_system/adr/` stay outside A6 (ISS-018).
2. **Two levels.** Home shows Requirements and Architecture as two peaks (Twin
   Peaks), the *valley* between them (vault status, latest changes, open
   issues, method ADRs) and Commons full-width underneath. Area pages
   `/req42`, `/arc42`, `/commons` show section tiles. Section routes are
   unchanged; `/req42` changes meaning from reading-order overview to area page.
3. **Architecture ships visible and empty** ("not captured yet") so adding the
   arc42 content types later is a catalog change.
4. **Visibility is a hide list** in `_system/dashboard.yaml` — the only file
   the dashboard writes, rewritten in place from a facilitator-only Configure
   dialog. Hidden sections keep their routes and search hits. `wiki.yaml`
   stays identity only. `make new` creates the file; `make sync` leaves it.
5. **Hamburger menu** (Configure · Theme · Who's here · Help · Reload ·
   Disconnect all) replaces the footer buttons; footer reads "wiki dashboard"
   and "wiki read-only". A `/help` page explains the dashboard and the model.
6. **Area colours** (blue req, green arc, red org) mean place, not action:
   tile eyebrows and top hairlines, area heading band, a 3 px bar under the
   topbar. Shared sections use two solid halves, never a gradient.

## Consequences

- The dashboard is no longer strictly read-only: it writes `dashboard.yaml`,
  via a read-write bind mount of that one file. Everything else stays `:ro`.
- Nav (ADR-0032) keeps Stakeholders, Quality and Issues on top although they
  now belong to Commons — the nav is about frequency, not ownership.
- Out-of-scope req42 sections (R2, R5, R6) still render as inactive tiles; a
  project hides them with `hidden: [R2, R5, R6]`.
- Follow-on: arc42 content types and solution-decision records, prototyped in a
  fresh `/new-project` vault and synced back; then A1–A6 get folders.
- `tests/test_catalog.py`, `test_dashboard_config.py`, `test_areas.py`,
  `test_home_layout.py`, `test_menu.py`, `test_help.py`, `test_area_chrome.py`
  pin this decision.
```

- [ ] **Step 2: Index, log, changelog, docs**

`_system/index.md`, ADR section, append:
`- [0033-dashboard-three-areas-two-levels-hide-list](adr/0033-dashboard-three-areas-two-levels-hide-list.md) — ADR-0033, dashboard follows the Systems42 sections diagram: three areas (Requirements · Architecture · Commons), two-level home with the valley, hide-list settings in \`_system/dashboard.yaml\` written by the dashboard, hamburger menu, /help, area colours; amends ADR-0025, ADR-0022`

`_system/log.md`, append:
```
## [2026-10-11] dashboard | three-area restructure (ADR-0033)
- Home: Requirements / valley / Architecture, Commons below; area pages /req42 /arc42 /commons; section routes unchanged.
- Settings: `_system/dashboard.yaml` hide list, Configure dialog (facilitator only); menu replaces footer buttons; /help.
- Spec `docs/superpowers/specs/2026-10-11-three-area-dashboard-design.md`, plan `docs/superpowers/plans/2026-10-11-three-area-dashboard.md`.
```

`CHANGELOG.md`: one entry under the current unreleased heading in the file's existing style naming the six decision points.

`_system/apps/dashboard/README.md`: replace the home-tile table with the three areas + valley, add rows for `/arc42`, `/commons`, `/help`, `/settings`, the menu, and `_system/dashboard.yaml`; update the file list (`catalog.py`, `help.md`, `static/settings.js`, `static/systems42-sections.svg`).

`docs/GETTING-STARTED.md`: in the dashboard section, mention the ≡ menu, Configure, who may save, and that `_system/dashboard.yaml` is hand-editable.

- [ ] **Step 3: Run the full suite one last time plus the project script test**

```bash
cd _system/apps/dashboard && for t in tests/test_*.py; do .venv/bin/python "$t" || echo "FAILED: $t"; done
cd ../../.. && _system/scripts/test-new-project.sh
```
Expected: no `FAILED:`, script all green. If `test_adr_metadata.py` validates every ADR's header, it now covers ADR-0033 too.

- [ ] **Step 4: Commit**

```bash
git add _system/adr/0033-dashboard-three-areas-two-levels-hide-list.md _system/index.md _system/log.md CHANGELOG.md _system/apps/dashboard/README.md docs/GETTING-STARTED.md
git commit -m "ADR-0033: dashboard follows the Systems42 sections diagram; index, log, changelog, docs

Co-Authored-By: Claude Fable 5.1 <noreply@anthropic.com>"
```

---

## Self-review notes

- **Spec coverage:** §1 catalog → Task 1–2; §2 home/area/section/help → Tasks 5–7, 9; §3 nav chrome (menu, footer, colour bar) → Tasks 4, 8; §4 config file, form, product split → Tasks 3, 8, 10; §5 colour → Task 4 (+ eyebrows in Task 5, Commons two-colour edge in Task 7); §6 tests → every task; §7 records → Task 11. Spec's "`/help` embeds inline SVG" is implemented as an `<img>` of the vendored SVG (same offline guarantee, no gradient defs in the page); spec's "catalog in `app.py`" became `catalog.py` next to it, copied into the image.
- **Type consistency:** `visible_sections(area_key)` / `visible_areas()` / `is_hidden()` (Task 3) are used by Tasks 4–7; `build_section_tile` keys (`id`, `key`, `scope`, `colors`) match `_tile.html`; `current_area` (Task 4) is used by crumbs (Task 6); `dataset.facilitator` set in Task 8's ping handler and read in `settings.js`.
- **Review Focus mapping:** 1 → `test_missing_file_hides_nothing`; 2 → `test_write_is_in_place_and_round_trips` + `dashboard.sh` guard; 3 → `test_hidden_section_drops_tile_but_route_stays`, `test_hidden_area_has_no_bar_but_still_renders`; 4 → `test_post_settings_is_facilitator_only`, `test_post_settings_rejects_unknown_ids_without_writing`, `test_unknown_hide_entry_is_a_warning_not_an_error`; 5 → `test_every_wiki_folder_belongs_to_exactly_one_section`.
