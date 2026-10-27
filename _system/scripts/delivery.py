#!/usr/bin/env python3
"""Check delivered functional requirements against their Git baseline.

The baseline is the newest commit that changed either `delivery` or
`delivery-checked` and whose resulting delivery state is `implemented` or
`partial`. An automatic transition to `outdated` does not replace that baseline.
The script compares the current page with its baseline version while ignoring
the two delivery metadata lines. Detected drift marks active delivery `outdated`
and prints a unified diff for human review.

Run from the vault root:
    python3 _system/scripts/delivery.py [FR-ID ...]
Use --dry-run to report drift without changing the page.
"""
from __future__ import annotations

import argparse
import difflib
import re
import subprocess
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("delivery.py needs PyYAML: pip install pyyaml")

ROOT = Path(__file__).resolve().parents[2]
WIKI = ROOT / "wiki" / "functional-requirements"
FM = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.DOTALL)
TRACKED_FIELDS = re.compile(r"^(?:delivery|delivery-checked)\s*:")
DELIVERY_VALUES = {"partial", "implemented", "outdated", "removed"}


def git(*args: str, root: Path = ROOT) -> str:
    result = subprocess.run(
        ["git", "-C", str(root), *args], text=True, capture_output=True, check=False
    )
    if result.returncode:
        raise RuntimeError(result.stderr.strip() or f"git {' '.join(args)} failed")
    return result.stdout


def metadata(text: str) -> dict:
    match = FM.match(text)
    if not match:
        raise ValueError("page has no YAML frontmatter")
    data = yaml.safe_load(match.group(1)) or {}
    if not isinstance(data, dict):
        raise ValueError("page frontmatter is not a YAML mapping")
    return data


def strip_delivery_lines(text: str) -> str:
    """Remove only the two delivery metadata lines, retaining all other bytes."""
    return "".join(line for line in text.splitlines(keepends=True)
                   if not TRACKED_FIELDS.match(line))


def baseline_commit(path: Path, root: Path) -> str | None:
    """Return the latest commit that recorded a checked active delivery.

    A drift finding may write ``delivery: outdated``. That transition must not
    become a new implementation baseline, or the next run would hide the drift.
    Only commits whose resulting state is ``implemented`` or ``partial`` count.
    """
    relative = path.relative_to(root).as_posix()
    commits = git("log", "--follow", "--format=%H", "-G",
                  r"^delivery(-checked)?:", "--", relative, root=root).splitlines()
    for commit in commits:
        # `-G` can include a patch where a context line matches; verify the
        # frontmatter values themselves changed in this commit.
        try:
            before = git("show", f"{commit}^:{relative}", root=root)
        except RuntimeError:
            before = ""
        after = git("show", f"{commit}:{relative}", root=root)
        try:
            before_meta, after_meta = metadata(before), metadata(after)
        except ValueError:
            before_meta, after_meta = {}, {}
        fields_changed = any(before_meta.get(key) != after_meta.get(key)
                             for key in ("delivery", "delivery-checked"))
        if fields_changed and after_meta.get("delivery") in {"implemented", "partial"}:
            return commit
    return None


def page_for_id(requirement_id: str, wiki: Path) -> Path | None:
    for path in sorted(wiki.glob("*.md")):
        try:
            if str(metadata(path.read_text(encoding="utf-8")).get("id", "")) == requirement_id:
                return path
        except (OSError, ValueError, yaml.YAMLError):
            continue
    return None


def write_delivery(path: Path, text: str, state: str) -> None:
    match = FM.match(text)
    if not match:
        raise ValueError("page has no YAML frontmatter")
    frontmatter = match.group(1)
    if re.search(r"^delivery\s*:", frontmatter, re.M):
        frontmatter = re.sub(r"^delivery\s*:.*$", f"delivery: {state}", frontmatter,
                             count=1, flags=re.M)
    else:
        frontmatter += f"\ndelivery: {state}"
    path.write_text("---\n" + frontmatter + "\n---\n" + text[match.end():], encoding="utf-8")


def inspect_page(path: Path, dry_run: bool, root: Path) -> tuple[bool, str]:
    text = path.read_text(encoding="utf-8")
    data = metadata(text)
    requirement_id = str(data.get("id") or path.stem)
    state = str(data.get("delivery") or "").strip()
    if state not in {"implemented", "partial", "outdated"}:
        return False, f"SKIP {requirement_id}: delivery is {state or 'absent'}"
    if not data.get("delivery-checked"):
        return True, f"ERROR {requirement_id}: delivery has no delivery-checked timestamp"

    baseline = baseline_commit(path, root)
    if not baseline:
        return True, (f"ERROR {requirement_id}: no committed change to delivery or "
                      "delivery-checked found; commit the delivery record first")
    relative = path.relative_to(root).as_posix()
    try:
        baseline_text = git("show", f"{baseline}:{relative}", root=root)
    except RuntimeError as exc:
        return True, f"ERROR {requirement_id}: cannot read baseline {baseline[:12]}: {exc}"

    old = strip_delivery_lines(baseline_text).splitlines(keepends=True)
    current = strip_delivery_lines(text).splitlines(keepends=True)
    if old == current:
        return False, f"OK {requirement_id}: no requirement-content drift since {baseline[:12]}"

    diff = "".join(difflib.unified_diff(
        old, current, fromfile=f"{requirement_id} at {baseline[:12]}",
        tofile=f"{requirement_id} current", n=3,
    ))
    lines = [f"DRIFT {requirement_id}: content changed since {baseline[:12]}", diff]
    if state != "outdated" and not dry_run:
        write_delivery(path, text, "outdated")
        lines[0] += " (marked outdated)"
    elif state != "outdated":
        lines[0] += " (dry run; not changed)"
    else:
        lines[0] += " (already outdated; no duplicate finding)"
    return True, "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("requirements", nargs="*", help="FR IDs; default checks all delivered pages")
    parser.add_argument("--root", type=Path, default=ROOT, help="vault Git root (default: repo root)")
    parser.add_argument("--dry-run", action="store_true", help="report drift without changing pages")
    args = parser.parse_args()
    root = args.root.resolve()
    wiki = root / "wiki" / "functional-requirements"
    if not (root / ".git").exists():
        print(f"ERROR: {root} is not a Git worktree", file=sys.stderr)
        return 2
    if args.requirements:
        paths = []
        for requirement_id in args.requirements:
            path = page_for_id(requirement_id, wiki)
            if path is None:
                print(f"ERROR {requirement_id}: functional requirement not found")
                return 2
            paths.append(path)
    else:
        paths = sorted(wiki.glob("*.md"))

    drift_or_error = False
    for path in paths:
        try:
            finding, output = inspect_page(path, args.dry_run, root)
        except (OSError, ValueError, yaml.YAMLError, RuntimeError) as exc:
            finding, output = True, f"ERROR {path.name}: {exc}"
        print(output)
        drift_or_error |= finding
    return 1 if drift_or_error else 0


if __name__ == "__main__":
    sys.exit(main())
