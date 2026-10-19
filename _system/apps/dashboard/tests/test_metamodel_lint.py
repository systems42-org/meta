"""The metamodel (DR-035) and its consumers — templates, wiki folders,
anchors, this dashboard's catalog — must agree. `_system/scripts/metamodel-lint.py`
diffs them; this test just runs it so the drift shows up with the other
contract tests. No pytest dependency.

Run from the dashboard dir:
    .venv/bin/python tests/test_metamodel_lint.py
"""
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]


def test_metamodel_lint_passes():
    r = subprocess.run([sys.executable, str(REPO / "_system" / "scripts" / "metamodel-lint.py")],
                       capture_output=True, text=True, cwd=REPO)
    assert r.returncode == 0, r.stdout + r.stderr
    print(r.stdout.strip())


if __name__ == "__main__":
    test_metamodel_lint_passes()
    print("ALL PASSED")
