# Changelog

What changed in the Systems42 **product** — the method files a project ships
with: `CLAUDE.md`, templates, anchors, workflows, skills, dashboard, docs. One
entry per user-visible change, newest first. Decisions behind the changes are
in `_system/adr/`; day-to-day operations on *this* wiki's content are in
`_system/log.md`, not here.

Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Unreleased changes sit at the top until the next Starter Kit release.

## [Unreleased]

### Added
- `_system/scripts/new-project.sh` and the `new-project` skill: create a fresh
  wiki from this one (`new`) carrying the method files and none of the content,
  or refresh those method files in a wiki created that way (`sync`). ADRs are
  inherited on creation and never synced. Tested by
  `_system/scripts/test-new-project.sh`. (ADR-0031, resolves ISS-006)
- `make new TARGET=<dir> NAME="<System>" [TAGLINE="..."]` and
  `make sync TARGET=<dir>`, wrapping the script.
- `CHANGELOG.md` (this file), shipped with every project.

### Fixed
- The Obsidian vault settings (`.obsidian/`, excluded files and themes) now
  ship with a spawned project; the guide had relied on them without the
  allow-list carrying them.

### Changed
- Dashboard: the Systems42 mark replaces the placeholder eye artwork in the
  hero, the topbar and the favicon (`static/systems42-logo.svg`,
  `static/systems42-favicon.png`).
- Dashboard: the topbar brand is omitted on the home page, where the hero
  already shows mark and name. (ADR-0032)
- Dashboard: the nav drops from nine entries to five — Goals · Stakeholders ·
  Backlog · Quality · Issues. Scope, Glossary, ADRs and the req42 reading-order
  page stay on the home tiles and gain a footer link row. (ADR-0032)
- Dashboard: ⌘K (Ctrl K on Windows/Linux) focuses search; `/` no longer does.
  (ADR-0032)
- `docs/GETTING-STARTED.md`: "Starting over" now describes spawning a fresh
  project instead of the removed `reset.sh`; file tree updated.

### Removed
- Dashboard placeholder artwork `etsu-logo.png` and `etsu-favicon.png`.
