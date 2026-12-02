"""Carry a project over to types and stereotypes (DR-044, metamodel 0.5).

Used by `migrate-stereotypes.py` (the migration a project runs once) and by
`delivery.py` (which compares a page with its delivery baseline as this
migration would have rewritten it, so the migration's own changes are no
drift). The metamodel it reads is the one in `model_root`: the product's,
since the migration runs from meta before sync brings the new files.
"""
from __future__ import annotations

import re
import subprocess
from pathlib import Path

import yaml

import metamodel as mm

FR_FOLDER = "wiki/functional-requirements"
LEGACY_LEVELS = ("epic", "feature", "story")
# The first dashboard release that reads the layout of metamodel 0.5. Step 2
# of DR-044 point 30 publishes it; the migration pins a project to it.
DASHBOARD_VERSION = "0.20.0"


# --- one page ----------------------------------------------------------------
def _blocks(fm: str) -> list[tuple[str | None, list[str]]]:
    """Frontmatter lines grouped by top-level key: (key, lines). A key's block
    runs over the indented or comment lines that follow it."""
    out: list[tuple[str | None, list[str]]] = []
    for line in fm.split("\n"):
        m = re.match(r"^([A-Za-z][\w-]*)\s*:", line)
        if m:
            out.append((m.group(1), [line]))
        elif out and (line.startswith((" ", "\t", "#")) or not line.strip()):
            out[-1][1].append(line)
        else:
            out.append((None, [line]))
    return out


def _empty(value: object) -> bool:
    return value is None or (isinstance(value, (str, list, dict)) and not value)


def migrate_page(text: str, model: mm.Metamodel, extra_names: dict[str, str] | None = None) -> str:
    """One wiki page: `notation:` becomes `stereotype:` on a functional
    requirement, empty keys that belong neither to the page's type nor to its
    stereotype go, and links to old metamodel names are rewritten."""
    fm, body = mm.split(text)
    if fm:
        data = mm.load_yaml(text)
        type_name = str(data.get("type") or "")
        if type_name == "functional-requirement" and "notation" in data and "stereotype" not in data:
            fm = re.sub(r"^notation:", "stereotype:", fm, count=1, flags=re.M)
            data["stereotype"] = data.pop("notation")
        if type_name in model.types:
            allowed = model.allowed_keys(type_name, str(data.get("stereotype") or ""))
            kept = []
            for key, lines in _blocks(fm):
                if key and key not in allowed and key in data and _empty(data[key]) \
                        and key in model.all_type_keys(type_name):
                    continue
                kept.extend(lines)
            fm = "\n".join(kept)
        text = f"---\n{fm}\n---\n{body}"
    return mm.rewrite_old_names(text, extra_names)


# --- the project ---------------------------------------------------------------
def legacy_requirements(root: Path) -> list[Path]:
    """FR pages from before DR-038: `stereotype:` holds a level, no `level:`."""
    folder = root / FR_FOLDER
    out = []
    for p in sorted(folder.glob("*.md")) if folder.is_dir() else []:
        fm, _ = mm.split(p.read_text(encoding="utf-8"))
        m = re.search(r"^stereotype:[ \t]*([^#\n]*)", fm, re.M)
        if m and m.group(1).strip().strip("\"'").lower() in LEGACY_LEVELS \
                and not re.search(r"^level:", fm, re.M):
            out.append(p)
    return out


def old_notation_files(root: Path) -> list[Path]:
    out = []
    for folder in (root / "custom" / "notations", root / "_system" / "notations"):
        out += [p for p in sorted(folder.glob("*.md")) if p.name != "README.md"] if folder.is_dir() else []
    return out


def old_product_files(root: Path) -> list[Path]:
    """`_templates/`, the metamodel files under their old names, and the old
    notation folders' READMEs, which sync would otherwise leave behind."""
    out: list[Path] = []
    for folder in (root / "_templates", root / "_system" / "metamodel" / "notations",
                   root / "_system" / "notations"):
        out += sorted(p for p in folder.rglob("*") if p.is_file()) if folder.is_dir() else []
    mmdir = root / "_system" / "metamodel"
    for p in sorted(mmdir.rglob("*.md")) if mmdir.is_dir() else []:
        if p.stem in mm.OLD_NAMES:
            out.append(p)
    readme = root / "custom" / "notations" / "README.md"
    if readme.is_file():
        out.append(readme)
    return sorted(set(out))


def reasons(root: Path) -> list[str]:
    """Why a project still needs this migration; empty when it does not."""
    out = []
    fr = root / FR_FOLDER
    pages = [p for p in sorted(fr.glob("*.md")) if re.search(r"^notation:", mm.split(
        p.read_text(encoding="utf-8"))[0], re.M)] if fr.is_dir() else []
    if pages:
        out.append(f"{len(pages)} functional requirement(s) with notation: instead of stereotype:")
    if (root / "_templates").is_dir():
        out.append("_templates/ instead of _system/templates/<language>/")
    if any((root / "_system" / "metamodel" / d).is_dir() for d in ("notations",)) or \
            any(p.stem in mm.OLD_NAMES for p in (root / "_system" / "metamodel").rglob("*.md")):
        out.append("metamodel files under their old names")
    if old_notation_files(root):
        out.append("project notations in custom/notations/ or _system/notations/")
    if re.search(r"^default_notation:", _read(root / "_system" / "wiki.yaml"), re.M):
        out.append("default_notation in _system/wiki.yaml")
    return out


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.is_file() else ""


def unsafe(root: Path, paths: list[Path]) -> list[str]:
    """Those of `paths` git could not bring back: uncommitted, untracked or
    ignored. Raises RuntimeError when git cannot answer."""
    if not paths:
        return []
    rel = [str(p.relative_to(root)) for p in paths]
    try:
        status = subprocess.run(["git", "-C", str(root), "-c", "core.quotePath=false", "status",
                                 "--porcelain", "--ignored", "--untracked-files=all", "--", *rel],
                                capture_output=True, text=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError) as e:
        raise RuntimeError(f"git status failed in {root}: {e}") from e
    return sorted({line[3:] for line in status.splitlines() if line[3:]})


def split_notation(path: Path, language: str) -> tuple[str, str, str]:
    """A notation file (definition and template in one) as (name, stereotype
    page, template). Comments other than levels markers move to the page."""
    text = path.read_text(encoding="utf-8")
    fm, body = mm.split(text)
    data = mm.load_yaml(text)
    name = str(data.get("name") or path.stem)
    fm = re.sub(r"^construct:\s*notation\s*$", "construct: stereotype", fm, flags=re.M)
    # The old contract made the whole body the template: it starts at the
    # title heading or at the first levels marker, whichever comes first.
    # What stands before it (mostly comments) is explanation.
    starts = [m.start() for m in (re.search(r"^# \{\{title\}\}", body, re.M),
                                  mm.LEVEL_MARK.search(body)) if m]
    cut = min(starts) if starts else len(body) - len(body.lstrip())
    explanation, template = body[:cut], body[cut:]
    guide: list[str] = []

    def take(match: re.Match) -> str:
        inner = match.group(1)
        if re.match(r"\s*(levels:|super\s*$)", inner):
            return match.group(0)
        guide.append(" ".join(inner.split()))
        return ""

    explanation = re.sub(r"<!--(.*?)-->\n?", take, explanation, flags=re.S)
    template = re.sub(r"[ \t]*<!--(.*?)-->[ \t]*\n?", take, template, flags=re.S)
    template = template.replace("&lt;", "<").replace("&gt;", ">")
    template = re.sub(r"<(?!!--)([^<>\n]+)>", r"{\1}", template)
    template = re.sub(r"\n{3,}", "\n\n", template)
    keys = [str(f["name"]) for f in data.get("fields") or [] if isinstance(f, dict) and f.get("name")]
    head = ("---\n" + "".join(f"{k}:\n" for k in keys) + "---\n\n") if keys else ""
    page = f"---\n{fm}\n---\n\n# Stereotype: {data.get('title') or name}\n"
    if data.get("summary"):
        page += f"\n{data['summary']}\n"
    if guide:
        page += "\n## Writing a page\n\n" + "\n\n".join(guide) + "\n"
    if explanation.strip():
        page += "\n" + explanation.strip() + "\n"
    return name, page, head + template


def project_names(root: Path, model: mm.Metamodel | None = None) -> dict[str, str]:
    """Old file names of a project's own notations and their new stereotype
    names, for rewriting links. Before the migration they come from the
    notation files, after it from the project's functional-requirement
    stereotypes (the notation files are gone by then)."""
    out = {p.stem: f"stereotype.functional-requirement.{_notation_name(p)}"
           for p in old_notation_files(root)}
    model = model or mm.Metamodel(root)
    folder = root / "custom" / "stereotypes"
    for p in sorted(folder.glob("stereotype.functional-requirement.*.md")) if folder.is_dir() else []:
        name = p.stem.split(".", 2)[2]
        if (model.stereotypes.get(("functional-requirement", name)) or {}).get("_custom"):
            out.setdefault(name, p.stem)
    return out


def _notation_name(path: Path) -> str:
    return str(mm.load_yaml(path.read_text(encoding="utf-8")).get("name") or path.stem)


def _inside(root: Path, path: Path) -> bool:
    """`path` is a regular file whose real location is inside `root`."""
    try:
        return not path.is_symlink() and path.resolve().is_relative_to(root.resolve())
    except OSError:
        return False


def migrate(root: Path, model_root: Path, log=print) -> list[str]:
    """Run the migration on `root`. Returns notes for the human; raises
    SystemExit with a message when it must not run."""
    root, model_root = Path(root), Path(model_root)
    legacy = legacy_requirements(root)
    if legacy or (root / "wiki" / "use-cases").is_dir():
        raise SystemExit("functional requirements from before DR-038 (stereotype: epic|feature|story "
                         "and no level:) or wiki/use-cases/ remain; run migrate-requirements first:\n"
                         + "\n".join(f"  {p.relative_to(root)}" for p in legacy))
    model = mm.Metamodel(model_root)
    if not model.types:
        raise SystemExit(f"no metamodel 0.5 types in {model_root}")
    language = str(mm.Metamodel(root).config.get("language") or mm.DEFAULT_LANGUAGE)

    # Everything is worked out and checked before the first write, so a
    # refusal leaves the project as it was. A second run after an
    # interrupted one accepts files this migration already wrote.
    writes: dict[Path, str] = {}
    notations = old_notation_files(root)
    names: dict[str, Path] = {}
    clashes = []
    extra_names: dict[str, str] = {}
    for p in notations:
        name = _notation_name(p)
        if name in names:
            clashes.append(f"{name} ({p.relative_to(root)} and {names[name].relative_to(root)})")
            continue
        names[name] = p
        _, page, template = split_notation(p, language)
        dest = root / "custom" / "stereotypes" / f"stereotype.functional-requirement.{name}.md"
        tdest = root / "custom" / "templates" / language / f"template.functional-requirement.{name}.md"
        for target, text in ((dest, page), (tdest, template)):
            if target.exists() and _read(target) != text:
                clashes.append(f"{name} ({target.relative_to(root)} exists)")
            writes[target] = text
        extra_names[p.stem] = dest.stem
    if clashes:
        raise SystemExit("these project notations exist twice (custom/notations/, _system/notations/, "
                         "or already as a stereotype or template under custom/); keep one copy each, "
                         "commit, and run again:\n" + "\n".join(f"  - {c}" for c in sorted(set(clashes))))

    # Nothing may be lost that git could not bring back.
    doomed = old_product_files(root) + notations
    at_risk = unsafe(root, doomed)
    if at_risk:
        raise SystemExit("these files would be deleted, but they are uncommitted, untracked or "
                         "ignored by git, so git could not bring them back:\n"
                         + "\n".join(f"  {p}" for p in at_risk)
                         + "\nCommit them (or move them away) and run again.")

    # The project's own stereotypes count for the pages that use them: those
    # already under custom/stereotypes/ and those this run is about to write.
    model = mm.Metamodel(model_root)
    model.stereotypes.update(mm.Metamodel(root).stereotypes)
    for name in names:
        model.stereotypes.setdefault(("functional-requirement", name),
                                     {"name": name, "extends": "functional-requirement", "_custom": True})

    texts = [p for p in sorted((root / "wiki").rglob("*.md"))] if (root / "wiki").is_dir() else []
    texts += sorted((root / "raw" / "sources").glob("*.md")) if (root / "raw" / "sources").is_dir() else []
    for folder in ("docs", "custom", ".agents"):
        base = root / folder
        texts += [p for p in sorted(base.rglob("*.md")) if "superpowers" not in p.parts] if base.is_dir() else []
    texts += [p for p in sorted(root.glob("*.md")) if p.name not in ("CHANGELOG.md",)]
    texts += [root / "_system" / "index.md"]
    outside, broken = [], []
    for p in texts:
        if not p.exists() or p in doomed or p in writes:
            continue
        if not _inside(root, p):
            outside.append(str(p.relative_to(root)))
            continue
        old = p.read_text(encoding="utf-8")
        try:
            if p.is_relative_to(root / "wiki"):
                new = migrate_page(old, model, extra_names)
            else:
                new = mm.rewrite_old_names(old, extra_names)
        except yaml.YAMLError as e:
            broken.append(f"{p.relative_to(root)}: {' '.join(str(e).split())}")
            continue
        if new != old:
            writes[p] = new
    if broken:
        raise SystemExit("these pages have frontmatter that is not valid YAML; fix them and run again:\n"
                         + "\n".join(f"  {b}" for b in broken))

    for target, text in writes.items():
        if target.exists() and _read(target) == text:
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    notes: list[str] = []
    for name, p in names.items():
        dest = root / "custom" / "stereotypes" / f"stereotype.functional-requirement.{name}.md"
        tdest = root / "custom" / "templates" / language / f"template.functional-requirement.{name}.md"
        log(f"  split {p.relative_to(root)} into {dest.relative_to(root)} and {tdest.relative_to(root)}")
        notes.append(f"check {dest.relative_to(root)}: its 'Writing a page' section came from template comments")
    changed = len(writes) - 2 * len(names)
    log(f"  rewrote {changed} file(s): notation: → stereotype:, empty keys outside type and stereotype, old metamodel links")
    if outside:
        notes.append("left alone, because they are symbolic links or lie outside the project; "
                     "rewrite old metamodel links in them by hand: " + ", ".join(outside))

    wiki_yaml = root / "_system" / "wiki.yaml"
    cfg = _read(wiki_yaml)
    if cfg:
        new = cfg
        m = re.search(r"^default_notation:[ \t]*([^#\n]*)(.*)$", new, re.M)
        if m and m.group(1).strip():
            new = new[:m.start()] + ("default_stereotypes:  # the stereotype new pages get, per type\n"
                                     f"  functional-requirement: {m.group(1).strip()}") + new[m.end():]
        elif m:
            new = new[:m.start()] + new[m.end() + 1:]
        new = re.sub(r"^# default_notation:.*$",
                     "# default_stereotypes: {functional-requirement: agile}  # optional: the stereotype new pages get, per type (FR-004)",
                     new, flags=re.M)
        new = re.sub(r'^(dashboard_version:[ \t]*)"?[^"#\n]*"?', rf'\g<1>"{DASHBOARD_VERSION}"', new, flags=re.M)
        if new != cfg:
            wiki_yaml.write_text(new, encoding="utf-8")
            log("  updated _system/wiki.yaml: default_stereotypes, dashboard_version")

    for p in doomed:
        if p.exists():
            p.unlink()
    for folder in (root / "_templates", root / "_system" / "metamodel" / "notations",
                   root / "_system" / "notations", root / "custom" / "notations"):
        if folder.is_dir():
            for d in sorted(folder.rglob("*"), reverse=True):
                if d.is_dir() and not any(d.iterdir()):
                    d.rmdir()
            if not any(folder.iterdir()):
                folder.rmdir()
    log(f"  deleted {len(doomed)} old file(s): _templates/, old metamodel names, notation files")
    return notes
