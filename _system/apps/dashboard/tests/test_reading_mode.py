"""FR-013 server contract and fixture for reading_mode.browser.cjs.

Run with .venv/bin/python tests/test_reading_mode.py; add --serve for the
optional browser checks (READING_TEST_PORT defaults to 18763).
"""
import os
import sys
import tempfile
from pathlib import Path

_tmp = tempfile.TemporaryDirectory()
_root = Path(_tmp.name)
_wiki = _root / "wiki"
(_wiki / "functional-requirements").mkdir(parents=True)
(_wiki / "glossary").mkdir()
(_wiki / "glossary" / "GLO-001-customer.md").write_text('''---
id: GLO-001
type: glossary
title: Customer & account holder
status: draft
---
# Customer
''')
(_wiki / "functional-requirements" / "FR-001-reading.md").write_text('''---
id: FR-001
type: functional-requirement
title: Reading example
status: draft
notation: agile
level: story
parent: []
sources: []
---
# Reading example

## Story

As a [[GLO-001-customer|customer]] I read [[GLO-001-customer]] and
[[GLO-001-customer|GLO-001]] and [[GLO-001]] with GLO-001 and FR-999.
See [[GLO-999-missing-term]] and [[user-story-format]].
ISO-25010 and SKU-123 are domain content, not wiki references.
The alias [[GLO-001-customer|Account "owner" <review>]] is plain wording.

**Acceptance criteria.**
- Keep the criterion visible.
- Keep `GLO-001` as literal example code.

```text
GLO-001 must stay in this code example.
```

## Hierarchy

- Parent: [[FR-001-reading|FR-001]]

### Technical details

Hidden with the hierarchy.

## Business rules

This section must remain visible.
''')
_story = _wiki / "functional-requirements" / "FR-001-reading.md"
_story.write_text(_story.read_text().replace("parent: []", 'parent: ["[[FR-002-feature]]"]'))
for _id, _slug, _level, _parent in (
    ("FR-002", "feature", "feature", '["[[FR-003-epic]]"]'),
    ("FR-003", "epic", "epic", "[]"),
):
    (_wiki / "functional-requirements" / f"{_id}-{_slug}.md").write_text(f'''---
id: {_id}
type: functional-requirement
title: Reading {_slug}
status: draft
notation: agile
level: {_level}
parent: {_parent}
---
# Reading {_slug}
''')
os.environ["WIKI_DIR"] = str(_wiki)
os.environ["RAW_SOURCES_DIR"] = str(_root / "sources")
os.environ["WIKI_CONFIG"] = str(_root / "wiki.yaml")
os.environ["DASHBOARD_CONFIG"] = str(_root / "dashboard.yaml")
os.environ["DASH_STARTUP_GRACE"] = "3600"
os.environ["DASH_HEARTBEAT_GRACE"] = "3600"
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import app  # noqa: E402


def test_reading_labels_and_safe_attributes():
    response = app.app.test_client().get("/functional-requirements/FR-001-reading")
    assert response.status_code == 200
    html = response.get_data(as_text=True)
    assert 'data-reading-label="customer"' in html
    assert html.count('data-reading-label="Customer &amp; account holder"') == 3
    assert 'data-reading-label="Account &#34;owner&#34; &lt;review&gt;"' in html
    assert 'data-reading-label="missing term"' in html
    assert 'data-reading-label="user story format"' in html
    assert 'id="reading-labels"' in html and '"GLO-001":' in html
    assert 'href="/page/glossary/GLO-001-customer"' in html
    assert 'aria-checked="false"' in html
    assert "reading-mode.js" in html


def test_other_pages_keep_their_rendering():
    html = app.app.test_client().get("/page/glossary/GLO-001-customer").get_data(as_text=True)
    assert "requirement-reading-page" not in html
    assert 'id="reading-mode-toggle"' in html
    assert 'data-reading-label=' not in app.render_markdown("[[GLO-001-customer]]", app.title_index())


if __name__ == "__main__":
    if "--serve" in sys.argv:
        app.app.run(host="127.0.0.1", port=int(os.environ.get("READING_TEST_PORT", "18763")), use_reloader=False)
    else:
        test_reading_labels_and_safe_attributes()
        test_other_pages_keep_their_rendering()
        print("OK: reading-mode labels, safe attributes, page isolation")
