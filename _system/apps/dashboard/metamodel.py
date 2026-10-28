"""Reader for `_system/metamodel/` (DR-035) — the explicit metamodel the
`/metamodel` help page explains.

Pure and Flask-free, like `catalog.py`: it parses the markdown pages (YAML
frontmatter = the contract, body = the explanation) into plain dicts and adds
nothing of its own. What the dashboard shows on top — colours, example pages
from the live wiki, the graph — is built in `app.py`.

The folder is read on every call. It is a dozen small files and changes only
when the schema changes, so no cache is worth its invalidation.
"""
from __future__ import annotations

import os
import re
from pathlib import Path

import yaml

_env = os.environ.get("METAMODEL_DIR")
METAMODEL_DIR = (Path(_env) if _env
                 else Path(__file__).resolve().parents[2] / "metamodel")
# The project's own requirement notations (`_system/notations/`, FR-023). Its
# own variable, because in Docker it is a mount of its own, not a sibling.
_env_n = os.environ.get("NOTATIONS_DIR")
NOTATIONS_DIR = Path(_env_n) if _env_n else METAMODEL_DIR.parent / "notations"

_FM = re.compile(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", re.DOTALL)
_H1 = re.compile(r"^#\s+.*$", re.MULTILINE)
_H2 = re.compile(r"^##\s+(.*)$", re.MULTILINE)
# A notation body is a page template cut into blocks by `<!-- levels: a, b -->`
# markers; a block is named by its first `## heading` or `**Label.**`.
_LEVELS = re.compile(r"^<!--\s*levels:\s*(.*?)\s*-->\s*$", re.MULTILINE)
_BLOCK_NAME = re.compile(r"^(?:##\s+(.+?)|\*\*(.+?)\*\*.*)$", re.MULTILINE)

# Framework order on the page and in the graph: the problem space first, then
# what both peaks share, then the planned solution space.
_FRAMEWORK_ORDER = ["req42", "commons", "arc42"]


def _read(path: Path) -> dict | None:
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return None
    m = _FM.match(text)
    if not m:
        return None
    try:
        meta = yaml.safe_load(m.group(1)) or {}
    except yaml.YAMLError:
        return None
    if not isinstance(meta, dict) or meta.get("type") != "metamodel":
        return None
    body = m.group(2).strip()
    meta["_body"] = body
    meta["_summary"] = summary_of(body)
    meta["_file"] = path.name
    return meta


def summary_of(body: str) -> str:
    """The first paragraph of a page body, heading dropped, as one line of
    markdown — the 'definition' column of the type table."""
    text = _H1.sub("", body, count=1).strip()
    head = re.split(r"\n\s*\n", text, maxsplit=1)[0]
    # a body that opens with a list has no lead paragraph; show nothing then
    if head.lstrip().startswith(("-", "*", "|", "#")):
        return ""
    return " ".join(line.strip() for line in head.splitlines())


def notation_sections(body: str) -> list[dict]:
    """The level-marked blocks of a notation body, in order: `{heading,
    levels}`. Text before the first marker (the Capture comment, the title)
    belongs to every level and is not a section."""
    marks = list(_LEVELS.finditer(body))
    out = []
    for i, m in enumerate(marks):
        end = marks[i + 1].start() if i + 1 < len(marks) else len(body)
        name = _BLOCK_NAME.search(body, m.end(), end)
        heading = (name.group(1) or name.group(2)).strip().rstrip(".") if name else ""
        out.append({"heading": heading,
                    "levels": [s.strip() for s in m.group(1).split(",") if s.strip()]})
    return out


def _load(folder: str, construct: str) -> list[dict]:
    d = METAMODEL_DIR / folder
    if not d.is_dir():
        return []
    out = []
    for p in sorted(d.glob("*.md")):
        fm = _read(p)
        if fm and fm.get("construct") == construct:
            out.append(fm)
    return out


def load() -> dict:
    """Everything the page needs, as plain dicts:

      meta         the meta-metamodel page (universal fields, lifecycles, constructs)
      frameworks   in display order, each with its `blocks`
      blocks       flat, in framework order, each with `framework` added
      types        in block order (then page order); `block_title` added
      notations    built-in and project-specific FR notation definitions
      relations    page order; `edges` as declared
      projections  page order
      rules        page order
      present      False when the folder is missing or empty
    """
    meta = _read(METAMODEL_DIR / "meta-metamodel.md") or {}
    frameworks = _load("frameworks", "framework")
    frameworks.sort(key=lambda f: (_FRAMEWORK_ORDER.index(f["name"])
                                   if f.get("name") in _FRAMEWORK_ORDER else 99))
    blocks: list[dict] = []
    for fw in frameworks:
        for b in fw.get("blocks") or []:
            blocks.append({**b, "framework": fw.get("name"), "area": fw.get("area")})
    block_pos = {b["id"]: i for i, b in enumerate(blocks)}
    block_by_id = {b["id"]: b for b in blocks}

    types = _load("types", "type")
    for t in types:
        b = block_by_id.get(t.get("block"))
        t["block_title"] = b["title"] if b else ""
        t["block_area"] = b["area"] if b else None
    types.sort(key=lambda t: (block_pos.get(t.get("block"), len(blocks)), t.get("name", "")))

    notations = _load("notations", "notation")
    if NOTATIONS_DIR.is_dir():
        for p in sorted(NOTATIONS_DIR.glob("*.md")):
            notation = _read(p)
            if notation and notation.get("construct") == "notation":
                notations.append(notation)
    for n in notations:
        n["_sections"] = notation_sections(n["_body"])
    notations.sort(key=lambda n: n.get("name", ""))

    return {
        "meta": meta,
        "frameworks": frameworks,
        "blocks": blocks,
        "types": types,
        "notations": notations,
        "relations": _load("relations", "relation"),
        "projections": _load("projections", "projection"),
        "rules": _load("rules", "rule"),
        "present": bool(types),
    }


def anchors(mm: dict) -> dict[str, str]:
    """Every page name and alias → the in-page anchor id the `/metamodel` page
    gives that construct (`type-goal`, `rel-goal`, `proj-…`, `rule-…`,
    `fw-…`, `notation-agile`), for resolving the `[[wikilinks]]` metamodel pages use
    among themselves. Prefixed, because a type and a relation may share a name."""
    out: dict[str, str] = {}
    # types last, so a bare `[[goal]]` means the type, not the relation
    for key, prefix in (("relations", "rel-"), ("frameworks", "fw-"), ("projections", "proj-"),
                        ("rules", "rule-"), ("notations", "notation-"), ("types", "type-")):
        for p in mm[key]:
            anchor = prefix + str(p["name"])
            out[str(p["name"])] = anchor
            for a in p.get("aliases") or []:
                out[str(a)] = anchor
    return out
