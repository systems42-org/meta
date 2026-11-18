"""A vault with broken, oddly typed and hostile pages — no pytest.

The dashboard walks the whole vault on every render (title and link
indexes), so one bad file used to be a 500 on *every* page: frontmatter that
is a string instead of a mapping, a blank `title:`, a single value where a
list belongs, bytes that are not UTF-8. And wiki text is written from
sources in raw/ (emails, tickets), so markup in a title or a body must come
out inert, not run in the room's browsers. `/page/<folder>/<stem>` must stay
inside wiki/.

Run from the dashboard dir:
    .venv/bin/python tests/test_hostile_vault.py
"""
import os
import re
import sys
import tempfile
from pathlib import Path

WIKI_FOLDERS = [
    "glossary", "goals", "stakeholders", "context", "external-interfaces",
    "data-models", "activity-models", "functional-requirements",
    "quality-requirements", "constraints", "issues", "building-blocks", "decisions",
]

_tmp = Path(tempfile.mkdtemp())
_wiki = _tmp / "wiki"
for _f in WIKI_FOLDERS:
    (_wiki / _f).mkdir(parents=True)


def _page(folder, stem, frontmatter, body="# T\n"):
    (_wiki / folder / f"{stem}.md").write_text(f"---\n{frontmatter}\n---\n{body}", encoding="utf-8")


# broken frontmatter: a string, a list
_page("issues", "ISS-001-string-frontmatter", "just a string")
_page("constraints", "CON-001-list-frontmatter", "- a\n- b")
# blank title, scalars where lists belong
_page("glossary", "GLO-001-blank-title", "id: GLO-001\ntitle:\nstatus: draft\ntags: single\naliases: Alias\nrelated: 7",
      "**Definition.** plain.\n")
_page("functional-requirements", "FR-001-scalar-parent",
      "id: FR-001\ntitle: Scalar parent\nnotation: agile\nlevel: story\nparent: 7\ngoal: 7")
_page("stakeholders", "STK-001-list-influence", "id: STK-001\ntitle: Lists\ninfluence: [high]\ninterest: [low]")
_page("context", "CTX-001-scalar-flows", "id: CTX-001\ntitle: Ctx\nrelated: 7")
_page("data-models", "DM-001-scalar-relationships", "id: DM-001\ntitle: Entity\nrelationships: 7\nparent: 7")
# not UTF-8
(_wiki / "glossary" / "GLO-002-latin1.md").write_bytes(
    b"---\nid: GLO-002\ntitle: Latin-1\n---\n**Definition.** Gr\xfc\xdfe.\n")
# hostile markup
_page("glossary", "GLO-003-hostile-title", 'id: GLO-003\ntitle: "<img src=x onerror=alert(1)>"',
      "**Definition.** <script>alert(2)</script> see [[GLO-004-linker]].\n")
_page("glossary", "GLO-004-linker", "id: GLO-004\ntitle: Linker",
      "**Definition.** Points at [[GLO-003-hostile-title]].\n\n"
      '<a href="javascript:alert(3)">click</a> <img src=x onerror=alert(4)>\n\n'
      "| a | b |\n|:--|--:|\n| 1 | 2 |\n\n```mermaid\ngraph TD; A-->B\n```\n")
_page("goals", "GOAL-001-vision", "id: GOAL-001\ntitle: Vision\nstereotype: vision",
      "# Vision\n\n## Vision\n\nA vision <script>alert(5)</script>.\n")
_page("goals", "GOAL-002-hostile-metric",
      'id: GOAL-002\ntitle: Objective\nstereotype: objective\nparent: "[[GOAL-001-vision]]"\n'
      'metric: "<b>bold</b> [[GLO-004-linker]]"\nbeneficiary: "[[STK-001-list-influence|The Beneficiary]]"')
_page("goals", "GOAL-003-numeric-beneficiary",
      'id: GOAL-003\ntitle: Numeric beneficiary\nstereotype: objective\nbeneficiary: 7')
# a markdown file one level above wiki/, which /page/../ used to serve
(_tmp / "outside.md").write_text("---\nid: OUT\ntitle: Outside\n---\nTOP SECRET\n", encoding="utf-8")

os.environ["WIKI_DIR"] = str(_wiki)
os.environ["WIKI_CONFIG"] = str(_tmp / "wiki.yaml")
os.environ["DASHBOARD_CONFIG"] = str(_tmp / "dashboard.yaml")
os.environ["RAW_SOURCES_DIR"] = str(_tmp / "sources")
os.environ["DOCS_DIR"] = str(_tmp / "docs")
# without a browser heartbeat the watchdog SIGTERMs this process (DR-022)
os.environ["DASH_STARTUP_GRACE"] = "3600"
os.environ["DASH_HEARTBEAT_GRACE"] = "3600"

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))  # import app.py

import app  # noqa: E402

GET_ROUTES = [
    "/", "/domain-terms", "/graph/domain-terms", "/issues", "/stakeholders", "/decisions",
    "/search", "/goals", "/entity-diagram", "/req42", "/req42/functional-requirements",
    "/arc42/building-blocks", "/req42/scope", "/req42/models", "/req42/quality",
    "/req42/constraints", "/arc42", "/commons", "/metamodel",
]


def _get(path):
    resp = app.app.test_client().get(path, follow_redirects=True)
    return resp.status_code, resp.get_data(as_text=True)


def test_no_route_breaks_on_a_bad_page():
    pages = [app._page_url(p.parent.name, p.stem) for p in _wiki.rglob("*.md")]
    for path in GET_ROUTES + pages:
        status, _ = _get(path)
        assert status == 200, f"{path} -> {status}"


def test_bad_fields_fall_back_instead_of_crashing():
    page = app._parse(_wiki / "glossary" / "GLO-001-blank-title.md", "glossary")
    assert page.title == "GLO-001-blank-title", page.title
    assert page.aliases == ["Alias"], page.aliases
    assert page.as_list("tags") == ["single"]
    assert app._parse(_wiki / "issues" / "ISS-001-string-frontmatter.md", "issues").meta == {}
    _, body = _get("/page/glossary/GLO-002-latin1")
    assert "Latin-1" in body


def test_titles_and_bodies_render_inert():
    _, body = _get("/page/glossary/GLO-004-linker")
    assert not re.search(r"<img[^>]*onerror", body), "a title or body ran as markup"
    assert "&lt;img src=x onerror=alert(1)&gt;" in body, "the hostile title is not shown escaped"
    assert "javascript:alert" not in body
    assert "<script>alert" not in body
    # what the wiki legitimately uses survives the sanitizer
    assert 'style="text-align:left"' in body, "table alignment lost"
    assert 'class="language-mermaid"' in body, "mermaid block lost its class"
    assert '<a class="wl" href="/page/glossary/GLO-003-hostile-title">' in body
    _, body = _get("/page/glossary/GLO-003-hostile-title")
    assert "<script>alert(2)" not in body
    _, glossary = _get("/domain-terms")
    assert "<script>alert(2)" not in glossary and not re.search(r"<img[^>]*onerror", glossary)


def test_frontmatter_strings_are_escaped():
    _, body = _get("/goals")
    assert "&lt;b&gt;bold&lt;/b&gt;" in body, "a frontmatter string rendered as markup"
    assert 'href="/page/glossary/GLO-004-linker"' in body, "its wikilink no longer resolves"
    assert "<script>alert(5)" not in body, "the vision paragraph ran as markup"


def test_a_single_beneficiary_is_shown():
    # `beneficiary: "[[STK-…]]"` is one beneficiary (it used to be iterated
    # letter by letter and vanish); `beneficiary: 7` must not crash /goals
    status, body = _get("/goals")
    assert status == 200
    assert "The Beneficiary" in body, "a single-string beneficiary was dropped"


def test_page_route_stays_inside_the_wiki():
    for folder in ("..", ".", ".obsidian"):
        status, body = _get(f"/page/{folder}/outside")
        assert status == 404 and "TOP SECRET" not in body, folder
    status, _ = _get("/page/no-such-folder/GLO-004-linker")
    assert status == 404


if __name__ == "__main__":
    test_no_route_breaks_on_a_bad_page()
    test_bad_fields_fall_back_instead_of_crashing()
    test_titles_and_bodies_render_inert()
    test_frontmatter_strings_are_escaped()
    test_a_single_beneficiary_is_shown()
    test_page_route_stays_inside_the_wiki()
    print("OK: broken, oddly typed and hostile pages render safely")
