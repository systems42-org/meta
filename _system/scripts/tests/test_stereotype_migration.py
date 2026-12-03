"""`_system/scripts/stereotype_migration.py` and the old-name rewrite in
`metamodel.py` (DR-044), unit by unit. The end-to-end migration runs in
`test-new-project.sh`. No pytest dependency.

Run from the repository root:
    python3 _system/scripts/tests/test_stereotype_migration.py
"""
import os
import stat
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO / "_system" / "scripts"))
import metamodel as mm  # noqa: E402
import stereotype_migration as sm  # noqa: E402

EXTRA = {"shall": "stereotype.functional-requirement.shall"}


def test_a_project_notation_name_matches_only_as_a_bare_wikilink_or_in_its_folder():
    new = "stereotype.functional-requirement.shall"
    cases = {
        "[[shall]]": f"[[{new}]]",
        "[[shall|shall form]]": f"[[{new}|shall form]]",
        "custom/notations/shall.md": f"custom/stereotypes/{new}.md",
        "_system/notations/shall.md": f"custom/stereotypes/{new}.md",
        "[guide](docs/shall.md)": "[guide](docs/shall.md)",
        "[[docs/shall]]": "[[docs/shall]]",
        "see shall.md": "see shall.md",
        "[[type-goal]] and types/type-goal.md": "[[type.goal]] and types/type.goal.md",
    }
    for old, want in cases.items():
        assert mm.rewrite_old_names(old, EXTRA) == want, (old, mm.rewrite_old_names(old, EXTRA))


def test_a_rewritten_file_keeps_its_permissions():
    with tempfile.TemporaryDirectory() as tmp:
        page = Path(tmp) / "page.md"
        page.write_text("old", encoding="utf-8")
        os.chmod(page, 0o640)
        sm._write(page, "new")
        assert page.read_text(encoding="utf-8") == "new"
        assert stat.S_IMODE(page.stat().st_mode) == 0o640, oct(page.stat().st_mode)
        fresh = Path(tmp) / "sub" / "fresh.md"
        sm._write(fresh, b"\x89PNG")
        umask = os.umask(0)
        os.umask(umask)
        assert stat.S_IMODE(fresh.stat().st_mode) == 0o666 & ~umask, oct(fresh.stat().st_mode)


def test_a_write_target_must_stay_inside_the_project():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp) / "project"
        (root / "custom").mkdir(parents=True)
        assert sm._inside(root, root / "custom" / "templates" / "en" / "t.md")
        assert not sm._inside(root, root / "custom" / "templates" / ".." / ".." / ".." / "t.md")
        assert not sm._inside(root, Path(tmp) / "elsewhere.md")
        (root / "custom" / "link").symlink_to(Path(tmp))
        assert not sm._inside(root, root / "custom" / "link" / "t.md")


if __name__ == "__main__":
    test_a_project_notation_name_matches_only_as_a_bare_wikilink_or_in_its_folder()
    test_a_rewritten_file_keeps_its_permissions()
    test_a_write_target_must_stay_inside_the_project()
    print("ALL PASSED")
