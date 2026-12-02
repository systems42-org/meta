#!/usr/bin/env python3
"""Assemble a new wiki page from its type's and stereotype's templates (DR-044).

    python3 _system/scripts/new-page.py <type> --title "<title>" [--stereotype <s>] [--level <l>]
                                        [--id <ID>] [--language <code>] [--stdout]

Agents always create pages with this script and never assemble them by hand.
It writes `<folder>/<ID>-<slug>.md` and prints the path; the agent then
replaces or deletes every `{…}` placeholder. `--stdout` prints the page
instead of writing it.

  - Frontmatter: the type template's keys, without fields whose `stereotypes:`
    leave this stereotype out, then the stereotype template's keys.
  - Body: the stereotype template replaces the type template's body; where it
    writes `<!-- super -->`, the type's body goes in. Without a stereotype
    template, the type template applies alone.
  - Levels: text before the first `<!-- levels: … -->` marker appears on every
    page; a block runs to the next marker or the end and stays only when it
    names the page's level.
  - Variables: `{{id}}` (the next free ID of the type, unless --id),
    `{{title}}` and `{{date}}` (today).

The stereotype defaults to `default_stereotypes` in wiki.yaml, then the
type's `default-stereotype`; the level to the stereotype's first level.
The language comes from `language:` in wiki.yaml, else `en`.
Requires PyYAML.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
import unicodedata
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import metamodel as mm  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]


def slug(title: str) -> str:
    text = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:60].rstrip("-") or "page"


def next_id(model: mm.Metamodel, type_name: str) -> str:
    spec = model.types[type_name]
    prefix = str(spec["prefix"])
    folder = model.root / str(spec["folder"])
    names = [p.name for p in folder.glob("*.md")] if folder.is_dir() else []
    # IDs are never reused: Git also knows pages that were deleted or renamed.
    try:
        names += subprocess.run(["git", "-C", str(model.root), "log", "--all", "--name-only",
                                 "--format=", "--", str(spec["folder"])],
                                capture_output=True, text=True, check=True).stdout.split()
    except (OSError, subprocess.CalledProcessError):
        pass
    numbers = [int(m.group(1)) for name in names
               if (m := re.match(rf"{re.escape(prefix)}-(\d+)", name.rsplit("/", 1)[-1]))]
    return f"{prefix}-{max(numbers, default=0) + 1:03d}"


def keep_level(body: str, level: str) -> str:
    """Drop the levels blocks that do not name `level`, and the markers."""
    out, keep = [], True
    for line in body.split("\n"):
        m = mm.LEVEL_MARK.match(line)
        if m:
            keep = not level or level in [x.strip() for x in m.group(1).split(",")]
            continue
        if keep:
            out.append(line)
    return "\n".join(out)


def assemble(model: mm.Metamodel, type_name: str, stereotype: str, level: str,
             language: str | None = None) -> str:
    """The empty page with its variables still in place."""
    if type_name not in model.types:
        raise SystemExit(f"new-page: unknown type {type_name}; one of {', '.join(sorted(model.types))}")
    type_tpl = model.template(type_name, language=language)
    if not type_tpl:
        raise SystemExit(f"new-page: no template.{type_name}.md for language {language or model.language}")
    tfm, tbody = mm.split(type_tpl.read_text(encoding="utf-8"))
    scoped = {str(f["name"]): f["stereotypes"] for f in model.types[type_name].get("fields", [])
              if f.get("stereotypes")}
    lines = []
    for line in tfm.split("\n"):
        key = line.split(":", 1)[0].strip()
        if key in scoped and stereotype not in scoped[key]:
            continue
        if key == "stereotype":
            line = f"stereotype: {stereotype}".rstrip()
        elif key == "level" and level:
            line = f"level: {level}"
        lines.append(line)
    body = tbody
    st_tpl = model.template(type_name, stereotype, language=language) if stereotype else None
    if st_tpl:
        sfm, sbody = mm.split(st_tpl.read_text(encoding="utf-8"))
        lines += [line for line in sfm.split("\n") if line.strip()]
        body = sbody
        if mm.SUPER_MARK in body:
            body = body.replace(mm.SUPER_MARK, tbody.strip("\n"))
    body = keep_level(body, level)
    body = re.sub(r"\n{3,}", "\n\n", body).strip("\n") + "\n"
    return "---\n" + "\n".join(lines) + "\n---\n\n" + body


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("type")
    ap.add_argument("--title", required=True)
    ap.add_argument("--stereotype", default=None)
    ap.add_argument("--level", default=None)
    ap.add_argument("--id", dest="page_id", default=None)
    ap.add_argument("--language", default=None)
    ap.add_argument("--stdout", action="store_true")
    ap.add_argument("--root", default=str(ROOT), help=argparse.SUPPRESS)
    args = ap.parse_args(argv)

    model = mm.Metamodel(Path(args.root))
    if args.type not in model.types:
        print(f"new-page: unknown type {args.type}; one of {', '.join(sorted(model.types))}", file=sys.stderr)
        return 2
    values = model.stereotype_values(args.type)
    field = model.stereotype_field(args.type)
    stereotype = args.stereotype if args.stereotype is not None else (model.default_stereotype(args.type)
                                                                      if field and field.get("required") else "")
    if stereotype and stereotype not in values:
        print(f"new-page: {stereotype} is not a stereotype of {args.type}; one of {', '.join(values)}",
              file=sys.stderr)
        return 2
    if field and field.get("required") and not stereotype:
        print(f"new-page: {args.type} needs --stereotype, one of {', '.join(values)}", file=sys.stderr)
        return 2
    levels = [str(x) for x in (model.stereotypes.get((args.type, stereotype)) or {}).get("levels") or []]
    level = args.level or (levels[0] if levels else "")
    if args.level and args.level not in levels:
        print(f"new-page: level {args.level} is not one of {', '.join(levels) or '(none)'}", file=sys.stderr)
        return 2

    page_id = args.page_id or next_id(model, args.type)
    text = assemble(model, args.type, stereotype, level, args.language)
    title = args.title.replace('"', "'")
    fm, body = mm.split(text)
    if re.search(r"[:#\[\]{}&*!|>'%@`]", title) or title != title.strip():
        fm = fm.replace("title: {{title}}", f'title: "{title}"')
    text = f"---\n{fm}\n---\n{body}"
    today = date.today().isoformat()
    text = text.replace("{{id}}", page_id).replace("{{title}}", args.title).replace("{{date}}", today)
    if args.stdout:
        sys.stdout.write(text)
        return 0
    path = model.root / str(model.types[args.type]["folder"]) / f"{page_id}-{slug(args.title)}.md"
    if path.exists():
        print(f"new-page: {path.relative_to(model.root)} exists", file=sys.stderr)
        return 1
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print(path.relative_to(model.root))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
