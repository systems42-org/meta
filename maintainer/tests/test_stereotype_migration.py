"""`sys42/method/scripts/stereotype_migration.py` and the old-name rewrite in
`metamodel.py` (DR-044). No pytest dependency.

Run from the repository root:
    python3 maintainer/tests/test_stereotype_migration.py
"""
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "sys42" / "method" / "scripts"))
import metamodel as mm  # noqa: E402
import stereotype_migration  # noqa: E402,F401  (delivery.py imports it)

def test_old_metamodel_names_are_rewritten_and_other_links_left_alone():
    cases = {
        "[[type-goal]] and types/type-goal.md": "[[type.goal]] and types/type.goal.md",
        "[[rel-goal|goal]]": "[[relation.goal|goal]]",
        "[[rel-ingested-pages]]": "[[relation.captured-pages]]",
        "notations/notation-agile.md": "stereotypes/stereotype.functional-requirement.agile.md",
        "_templates/goal.md": "_system/templates/en/template.goal.md",
        "[guide](docs/shall.md) and [[my-type-goal]]": "[guide](docs/shall.md) and [[my-type-goal]]",
    }
    for old, want in cases.items():
        assert mm.rewrite_old_names(old) == want, (old, mm.rewrite_old_names(old))


if __name__ == "__main__":
    test_old_metamodel_names_are_rewritten_and_other_links_left_alone()
    print("ALL PASSED")
