"""No wiki text reaches a page as live markup, on any route — no pytest.

The dashboard sanitizes where HTML is built from wiki content (render_markdown,
the snippet helpers, escaped labels and frontmatter strings). A new helper that
forgets to would bring the XSS back without any other test noticing, so this
one does not look at helpers at all: it builds a vault from `_templates/` in
which every text field of every content type, every list entry, the body and
the project identity carry the same hostile payload, renders every route, and
checks that none of it arrived live.

"Live" means what a browser would build: a script element running the text,
an event-handler attribute, a `javascript:` link, or an id / class that would
take over the page's own controls (the settings dialog, filter buttons). The
page is read with an HTML parser, so escaped text is inert, as it should be.

Run from the dashboard dir:
    .venv/bin/python tests/test_hostile_every_type.py
"""
import os
import re
import sys
import tempfile
from html.parser import HTMLParser
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[4]          # the vault root (…/_templates)
MARK = "XSSMARK"
PAYLOAD = (f'<script>{MARK}()</script><img src=x onerror={MARK}()>'
           f'<a href="javascript:{MARK}()">j</a>'
           f'<span id="settings-dialog" class="fbtn">{MARK}span</span>')

TYPE_FOLDERS = {
    "glossary-term": "glossary", "goal": "goals", "stakeholder": "stakeholders",
    "context": "context", "external-interface": "external-interfaces",
    "data-model": "data-models", "activity-model": "activity-models",
    "functional-requirement": "functional-requirements",
    "quality-requirement": "quality-requirements", "constraint": "constraints",
    "building-block": "building-blocks", "decision-record": "decisions", "issue": "issues",
}
# fields that steer which projection a page lands in: kept as the template has
# them in one variant, so the hostile page actually shows up in that projection
STRUCTURAL = {"id", "type", "status", "stereotype", "notation", "level", "kind", "parent"}

_tmp = Path(tempfile.mkdtemp())
_wiki = _tmp / "wiki"
_sources = _tmp / "sources"
_sources.mkdir(parents=True)


def _template_fields(name: str) -> dict:
    text = (ROOT / "_templates" / f"{name}.md").read_text(encoding="utf-8")
    front = text.split("---")[1]
    return yaml.safe_load(re.sub(r"\{\{\w+\}\}", "x", front)) or {}


def _hostile(value, keep: bool):
    if keep:
        return value
    if isinstance(value, list):
        return [PAYLOAD, f"[[{PAYLOAD}]]"]
    if isinstance(value, dict):
        return {k: PAYLOAD for k in value}
    return PAYLOAD


def _write(path: Path, meta: dict) -> None:
    body = (f"# {PAYLOAD}\n\n**Definition.** {PAYLOAD}\n\n**Snapshot.** {PAYLOAD}\n\n"
            f"## Vision\n\n{PAYLOAD}\n\n- **Purpose.** {PAYLOAD}\n- **Advantage.** {PAYLOAD}\n\n"
            f"| a | b |\n|---|---|\n| {PAYLOAD} | x |\n\n> [!note] {PAYLOAD}\n")
    path.write_text("---\n" + yaml.safe_dump(meta, allow_unicode=True) + "---\n" + body,
                    encoding="utf-8")


for _name, _folder in TYPE_FOLDERS.items():
    (_wiki / _folder).mkdir(parents=True)
    fields = _template_fields(_name)
    prefix = str(fields.get("id") or "X-000").split("-")[0]
    for n, structural_kept in enumerate((True, False), start=1):
        meta = {k: _hostile(v, structural_kept and k in STRUCTURAL) for k, v in fields.items()}
        meta["id"] = f"{prefix}-00{n}"
        meta["title"] = PAYLOAD
        if "parent" in meta and structural_kept:
            meta["parent"] = []
        _write(_wiki / _folder / f"{prefix}-00{n}-hostile.md", meta)
# a second goal that is the vision, so the objective above has one to hang under
_write(_wiki / "goals" / "GOAL-009-vision.md",
       {"id": "GOAL-009", "title": PAYLOAD, "stereotype": "vision", "beneficiary": [PAYLOAD]})
_src = {k: _hostile(v, k in {"id", "type"}) for k, v in _template_fields("source").items()}
_src.update(id="SRC-001", title=PAYLOAD,
            **{"ingested-pages": [PAYLOAD, "[[GLO-001-hostile]]"]})
_write(_sources / "SRC-001-hostile.md", _src)
(_tmp / "wiki.yaml").write_text(yaml.safe_dump({"system_name": PAYLOAD, "tagline": PAYLOAD,
                                                "about_label": PAYLOAD}), encoding="utf-8")

os.environ["WIKI_DIR"] = str(_wiki)
os.environ["WIKI_CONFIG"] = str(_tmp / "wiki.yaml")
os.environ["DASHBOARD_CONFIG"] = str(_tmp / "dashboard.yaml")
os.environ["RAW_SOURCES_DIR"] = str(_sources)
os.environ["DOCS_DIR"] = str(_tmp / "docs")
# without a browser heartbeat the watchdog SIGTERMs this process (DR-022)
os.environ["DASH_STARTUP_GRACE"] = "3600"
os.environ["DASH_HEARTBEAT_GRACE"] = "3600"

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))  # import app.py

import app  # noqa: E402

class _LiveMarkup(HTMLParser):
    """Collects what a browser would really build from the page: elements and
    attributes, not text (escaped markup in text or attribute values is inert,
    and so is JSON inside <script type="application/json"> with < escaped)."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.problems, self.dialog_ids, self._script, self._class = [], 0, None, None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        for name, value in attrs:
            if name.startswith("on") and MARK in (value or ""):
                self.problems.append(f"<{tag} {name}=…> event handler from wiki text")
            if name in ("href", "src") and (value or "").strip().lower().startswith("javascript:"):
                self.problems.append(f"<{tag} {name}=javascript:…>")
        if a.get("id") == "settings-dialog":
            self.dialog_ids += 1
        if tag == "script":
            self._script = (a.get("type") or "").lower()
        self._class = a.get("class") or ""

    def handle_endtag(self, tag):
        if tag == "script":
            self._script = None

    def handle_data(self, data):
        if self._script is not None and self._script != "application/json" and MARK in data:
            self.problems.append(f"<script> running wiki text: {data[:60]!r}")
        if f"{MARK}span" in data and "fbtn" in (self._class or "").split():
            self.problems.append("a wiki element carrying the page's own class `fbtn`")


def _routes() -> list[str]:
    urls = [str(r) for r in app.app.url_map.iter_rules()
            if "GET" in r.methods and "<" not in str(r)
            and str(r) not in ("/presence/count", "/presence/list", "/settings")]
    urls += [app._page_url(p.parent.name, p.stem) for p in _wiki.rglob("*.md")]
    urls += [f"/source/{p.stem}" for p in _sources.glob("*.md")]
    urls += ["/data-model?focus=DM-001-hostile", "/data-model?context=" + PAYLOAD]
    return urls


def test_no_route_renders_wiki_text_as_live_markup():
    client = app.app.test_client()
    problems = []
    for url in _routes():
        resp = client.get(url, follow_redirects=True)
        if resp.status_code >= 500:
            problems.append(f"{url}: HTTP {resp.status_code}")
            continue
        parser = _LiveMarkup()
        parser.feed(resp.get_data(as_text=True))
        problems += [f"{url}: {p}" for p in parser.problems]
        if parser.dialog_ids > 1:
            problems.append(f"{url}: a second element with id=settings-dialog")
    assert not problems, "\n".join(problems)


def test_the_payload_was_actually_rendered():
    # guard against a vacuous pass: the hostile text must reach the pages, escaped
    body = app.app.test_client().get("/page/glossary/GLO-001-hostile").get_data(as_text=True)
    assert MARK in body and "&lt;script&gt;" in body


if __name__ == "__main__":
    test_the_payload_was_actually_rendered()
    test_no_route_renders_wiki_text_as_live_markup()
    print(f"OK: {len(_routes())} routes render a hostile vault inert")
