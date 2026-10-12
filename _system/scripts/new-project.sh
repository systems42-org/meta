#!/usr/bin/env bash
#
# Create a fresh Systems42 requirements wiki from this one, or refresh the
# method files of an existing one — without ever copying project content
# (ADR-0031, resolving ISS-006).
#
#   _system/scripts/new-project.sh new  <target-dir> --name "<System>" [--tagline "<one line>"] [--no-git]
#   _system/scripts/new-project.sh sync <target-dir>
#
# `new`  copies the PRODUCT paths (schema, templates, anchors, workflows,
#        skills, dashboard, docs) into an empty <target-dir>, resets the
#        project files (wiki/, raw/, wiki.yaml, index.md, log.md), and makes
#        an initial git commit.
# `sync` re-copies the product paths into an existing project so that method
#        fixes made here flow forward. It never touches wiki/, raw/, wiki.yaml,
#        index.md or log.md, keeps skills and docs the project added, and
#        leaves _system/adr/ alone (the project owns its decision history from
#        creation on) — it only reports ADRs present here but absent there.
#
# Run it from the project you want to copy FROM: every Systems42 instance
# carries this script, so a customised wiki can spawn another in its image.
#
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC_ROOT="$(cd "$HERE/../.." && pwd)"

# --- the product allow-list ---------------------------------------------------
# Single files, copied as-is.
PRODUCT_FILES=(CLAUDE.md README.md CHANGELOG.md Makefile dashboard.sh .gitignore _system/README.md)
# Directories owned entirely by the product: mirrored, stale files removed on sync.
PRODUCT_DIRS_MIRROR=(_templates _system/anchors _system/workflows _system/scripts _system/apps raw/examples)
# Directories the product ships but a project may add to: merged, nothing removed.
# .obsidian carries the vault settings the guide relies on (excluded files, themes);
# workspace.json is gitignored and never travels.
PRODUCT_DIRS_MERGE=(docs .claude/skills .obsidian)
# Copied on `new` only — see header.
ADR_DIR=_system/adr
# ADRs a new project inherits: the Nygard template and the three foundational
# decisions (record decisions, the content-type taxonomy, issues as a meta
# type). Every other ADR is this repository's own history and stays here; a
# project numbers its decisions from 0004. CLAUDE.md and the templates still
# cite meta ADRs by number — those point at this repository.
INHERITED_ADRS="0000 0001 0002 0003"
# Never shipped. Patterns are relative to each rsync'd directory, so the
# anchored '/superpowers/' hits docs/superpowers (this repo's own dev specs and
# plans) and nothing else.
RSYNC_EXCLUDES=(--exclude '/superpowers/' --exclude '.venv/' --exclude '__pycache__/'
                --exclude '*.pyc' --exclude '.pytest_cache/' --exclude '.DS_Store'
                --exclude 'workspace.json' --exclude 'workspace-mobile.json')

usage() { sed -n '2,24p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//'; exit "${1:-0}"; }
die()   { echo "new-project.sh: $*" >&2; exit 1; }

copy_product() {  # copy_product <target> <mirror|merge-only>
  local target="$1" mode="$2" p
  for p in "${PRODUCT_FILES[@]}"; do
    mkdir -p "$target/$(dirname "$p")"
    rsync -a "$SRC_ROOT/$p" "$target/$p"
  done
  for p in "${PRODUCT_DIRS_MIRROR[@]}"; do
    [ -d "$SRC_ROOT/$p" ] || continue
    mkdir -p "$target/$p"
    if [ "$mode" = mirror ]; then
      rsync -a --delete "${RSYNC_EXCLUDES[@]}" "$SRC_ROOT/$p/" "$target/$p/"
    else
      rsync -a "${RSYNC_EXCLUDES[@]}" "$SRC_ROOT/$p/" "$target/$p/"
    fi
  done
  for p in "${PRODUCT_DIRS_MERGE[@]}"; do
    [ -d "$SRC_ROOT/$p" ] || continue
    mkdir -p "$target/$p"
    rsync -a "${RSYNC_EXCLUDES[@]}" "$SRC_ROOT/$p/" "$target/$p/"
  done
}

adr_title() {  # first "# ADR-NNNN: Title" line -> "Title"
  sed -n 's/^# ADR-[0-9]*: *//p' "$1" | head -1
}

write_index() {  # write_index <target>
  local target="$1" f base id title
  {
    cat <<'EOF'
# Index

Content catalog, one line per page, grouped by type. The agent updates this on
every capture (`_system/workflows/capture.md`, step 7).

## Glossary

## Goals

## Stakeholders

## Context

## External interfaces

## Data models

## Activity models

## Use cases

## Functional requirements

## Quality requirements

## Constraints

## Issues

## Sources

## Architecture Decisions (ADR)

EOF
    for f in "$target/$ADR_DIR"/*.md; do
      base="$(basename "$f" .md)"; id="${base%%-*}"
      if [ "$id" = 0000 ]; then title="the Nygard template"; else title="$(adr_title "$f")"; fi
      echo "- [$base](adr/$base.md) — ADR-$id, $title"
    done
  } > "$target/_system/index.md"
}

write_log() {  # write_log <target> <name> <source-ref>
  local target="$1" name="$2" ref="$3"
  cat > "$target/_system/log.md" <<EOF
# Log

Append-only. One entry per operation. Keep the prefix exact so the log is
greppable: \`grep '^## \[' _system/log.md | tail -5\`.

<!-- Format (indented so the grep above does not match it):
    ## [YYYY-MM-DD] <op> | <subject>
    - Source / scope, grill gate, created, updated, issues, open questions
-->

## [$(date +%Y-%m-%d)] new-project | $name
- Created with \`_system/scripts/new-project.sh new\` from $ref.
- Product paths copied (schema, templates, anchors, workflows, skills, dashboard, docs); ADR-0001 to ADR-0003 inherited as the foundation (plus the template) — this project's own decisions start at ADR-0004. Other ADR numbers cited in CLAUDE.md refer to the Systems42 meta repository.
- \`wiki/\` and \`raw/\` start empty. Next step: \`_system/workflows/bootstrap.md\`.
EOF
}

write_wiki_yaml() {  # write_wiki_yaml <target> <name> <tagline>
  local target="$1" name="$2" tagline="$3"
  cat > "$target/_system/wiki.yaml" <<EOF
# Project identity for this requirements wiki.
#
# The dashboard reads this file live; edit it and refresh the browser.
system_name: "$name"  # the system whose requirements this vault holds
tagline: "$tagline"  # one line, shown under the name in the dashboard hero
EOF
}

write_dashboard_yaml() {  # write_dashboard_yaml <target>
  cat > "$1/_system/dashboard.yaml" <<'EOF'
# Dashboard settings — written by the dashboard's Configure dialog (facilitator
# only); hand-editable too. Everything is visible unless listed here.
# `hidden` takes area keys (requirements | architecture | commons) and/or
# section IDs (R1-R6, A1-A6, C1-C6) from the Systems42 sections diagram.
hidden: []
EOF
}

cmd_new() {
  local target="" name="" tagline="" do_git=1
  while [ $# -gt 0 ]; do
    case "$1" in
      --name)    name="${2:-}"; shift 2 ;;
      --tagline) tagline="${2:-}"; shift 2 ;;
      --no-git)  do_git=0; shift ;;
      -h|--help) usage ;;
      -*)        die "unknown option: $1" ;;
      *)         [ -z "$target" ] || die "unexpected argument: $1"; target="$1"; shift ;;
    esac
  done
  [ -n "$target" ] || die "new: missing <target-dir>"
  [ -n "$name" ]   || die "new: --name is required (the system whose requirements the new wiki holds)"
  if [ -e "$target" ] && [ -n "$(ls -A "$target" 2>/dev/null)" ]; then
    die "new: $target exists and is not empty — use 'sync' to refresh an existing project"
  fi
  mkdir -p "$target"
  target="$(cd "$target" && pwd)"

  echo "Creating $name in $target"
  copy_product "$target" mirror
  mkdir -p "$target/$ADR_DIR"
  local id
  for id in $INHERITED_ADRS; do
    cp "$SRC_ROOT/$ADR_DIR"/"$id"-*.md "$target/$ADR_DIR/"
  done

  local d
  for d in "$SRC_ROOT"/wiki/*/; do
    mkdir -p "$target/wiki/$(basename "$d")"; touch "$target/wiki/$(basename "$d")/.gitkeep"
  done
  for d in raw raw/ingested raw/sources raw/assets; do
    mkdir -p "$target/$d"; touch "$target/$d/.gitkeep"
  done

  local ref="$SRC_ROOT"
  if git -C "$SRC_ROOT" rev-parse --short HEAD >/dev/null 2>&1; then
    ref="$(basename "$SRC_ROOT") @ $(git -C "$SRC_ROOT" rev-parse --short HEAD)"
  fi
  write_wiki_yaml "$target" "$name" "$tagline"
  write_dashboard_yaml "$target"
  write_index "$target"
  write_log "$target" "$name" "$ref"

  if [ "$do_git" -eq 1 ]; then
    if [ ! -d "$target/.git" ]; then git -C "$target" init -q; fi
    git -C "$target" add -A
    git -C "$target" -c user.name="${GIT_AUTHOR_NAME:-new-project.sh}" \
                     -c user.email="${GIT_AUTHOR_EMAIL:-new-project@localhost}" \
                     commit -q -m "Create $name requirements wiki from Systems42 ($ref)"
  fi

  cat <<EOF

Done. Next:
  1. cd "$target"
  2. open it in Obsidian and start Claude Code there
  3. tell the agent: "Run the bootstrap workflow"
EOF
}

cmd_sync() {
  local target="${1:-}"
  [ -n "$target" ] || die "sync: missing <target-dir>"
  [ -f "$target/_system/wiki.yaml" ] || die "sync: $target is not a Systems42 project (no _system/wiki.yaml)"
  target="$(cd "$target" && pwd)"
  [ "$target" != "$SRC_ROOT" ] || die "sync: target is this project"

  echo "Syncing product files from $SRC_ROOT into $target"
  copy_product "$target" mirror

  local f missing=0
  for f in "$SRC_ROOT/$ADR_DIR"/*.md; do
    [ -e "$target/$ADR_DIR/$(basename "$f")" ] || missing=$((missing + 1))
  done
  if [ "$missing" -gt 0 ]; then
    echo
    echo "$missing ADRs of this repository are not in the target — by design: a project inherits"
    echo "only ADR-0001..0003 and ADRs are never synced. To see them: diff <(ls $SRC_ROOT/$ADR_DIR) <(ls $target/$ADR_DIR)"
  fi
  echo
  echo "Done. Review with: git -C \"$target\" status"
}

case "${1:-}" in
  new)  shift; cmd_new "$@" ;;
  sync) shift; cmd_sync "$@" ;;
  -h|--help|"") usage ;;
  *) die "unknown command: $1 (expected new|sync)" ;;
esac
