"""Decision records (wiki/decisions/, DR-034) parse and render — no pytest.

Like the former ADR test, one part deliberately reads this repository's real
`wiki/decisions/`: the records were migrated from Nygard ADRs by script, and a
defect there (a kind outside the enum, a title with raw markdown, a lost
former-ADR alias) would show on /decisions, not in the parser. The other part
renders /decisions over a temp wiki.

Run from the dashboard dir:
    .venv/bin/python tests/test_decisions.py
"""
import os
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]

_tmp = Path(tempfile.mkdtemp())
os.environ["WIKI_DIR"] = str(REPO / "wiki")          # the real decision records
os.environ["WIKI_CONFIG"] = str(_tmp / "wiki.yaml")
os.environ["DASHBOARD_CONFIG"] = str(_tmp / "dashboard.yaml")
os.environ["DASH_STARTUP_GRACE"] = "3600"
os.environ["DASH_HEARTBEAT_GRACE"] = "3600"

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))  # import app.py

import app  # noqa: E402

KNOWN_STATUSES = {"draft", "review", "accepted", "deprecated"}


def _decisions():
    with app.app.test_request_context():
        items = app.load_decisions()
    assert items, f"no decision records parsed from {os.environ['WIKI_DIR']}/decisions"
    return items


def test_every_decision_has_a_known_status_and_kind():
    bad = [(d["id"], d["status"], d["kind"]) for d in _decisions()
           if d["status"] not in KNOWN_STATUSES or d["kind"] not in app.DECISION_KINDS]
    assert not bad, f"decisions with an unknown status or kind: {bad}"


def test_every_decision_has_a_decided_date():
    bad = [d["id"] for d in _decisions() if d["decided"] in ("", "—")]
    assert not bad, f"decisions without a decided date: {bad}"


def test_no_decision_title_shows_raw_markdown():
    bad = [(d["id"], d["title"]) for d in _decisions() if "*" in d["title"] or "`" in d["title"]]
    assert not bad, f"decision titles rendering markdown literally: {bad}"


def test_migrated_decisions_keep_their_former_adr_number():
    """ADR-NNNN became DR-NNN (DR-034); the alias keeps old references findable."""
    for d in _decisions():
        n = int(d["id"].split("-")[1])
        if n < 34:
            assert d["aliases"] == [f"ADR-{n:04d}"], (d["id"], d["aliases"])


def test_decisions_page_lists_records_with_kind_filter():
    body = app.app.test_client().get("/decisions").get_data(as_text=True)
    assert "DR-034" in body and 'data-kind="business"' in body
    for k in ("architecture", "business", "undefined"):
        assert f'data-filter="{k}"' in body, k
    assert 'data-aliases="ADR-0012"' in body


def test_old_adr_urls_redirect():
    c = app.app.test_client()
    r = c.get("/adrs")
    assert r.status_code == 301 and r.headers["Location"].endswith("/decisions")
    r = c.get("/page/adr/0012-functional-requirement-stereotypes")
    assert r.status_code == 301
    assert r.headers["Location"].endswith("/page/decisions/DR-012-functional-requirement-stereotypes")
    r = c.get("/page/adr/0010-stakeholder-aliases-field")   # re-filed, no DR
    assert r.status_code == 301 and r.headers["Location"].endswith("/decisions")


def test_decision_detail_page_renders():
    body = app.app.test_client().get(
        "/page/decisions/DR-034-decisions-as-madr-records-in-the-wiki").get_data(as_text=True)
    assert "Considered Options" in body and "Decision Outcome" in body


if __name__ == "__main__":
    test_every_decision_has_a_known_status_and_kind()
    test_every_decision_has_a_decided_date()
    test_no_decision_title_shows_raw_markdown()
    test_migrated_decisions_keep_their_former_adr_number()
    test_decisions_page_lists_records_with_kind_filter()
    test_old_adr_urls_redirect()
    test_decision_detail_page_renders()
    print(f"OK: {len(_decisions())} decision records parse, render and redirect")
