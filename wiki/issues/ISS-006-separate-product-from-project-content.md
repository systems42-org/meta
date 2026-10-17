---
id: ISS-006
type: issue
title: How are product files separated from project content?
status: resolved
created: 2026-10-07
updated: 2026-10-10
sources: ["[[SRC-004-additional-requirements]]"]
related: ["[[CON-003-systems42-is-built-with-systems42]]", "[[GLO-002-starter-kit]]", "[[DR-031-product-export-via-allow-list-script]]"]
tags: [issue]
severity: major
kind: risk
raised-by: agent
resolved: 2026-10-10
---

# How are product files separated from project content?

**What's unresolved.** This repository holds both the **product** (templates,
anchors, workflows, skills, dashboard — what the [[GLO-002-starter-kit|Starter Kit]]
ships) and the **project content** (Systems42's own `wiki/`, `raw/`, log, index,
`wiki.yaml`). The human wants them separated later but has no approach yet
(2026-10-07).

**Affects.** [[CON-003-systems42-is-built-with-systems42|CON-003]],
[[GLO-002-starter-kit|GLO-002]], every Starter Kit release.

**Context / evidence.** Risk: project-specific content leaks into the shipped
product — e.g. the filled `wiki/`, `wiki.yaml` naming "Systems42", or
Systems42-specific statements in `CLAUDE.md`. Until separation, product files
should stay free of project-specific content.

**Options.**
1. **Git submodule** — product in its own repo, included here as a submodule; clean boundary, but submodule workflows are error-prone.
2. **Git subtree** — product directories split out with history; simpler for contributors, harder to sync both ways.
3. **Export / build step** — keep one repo, generate the Starter Kit ZIP from an explicit allow-list of product paths; cheap now, boundary only enforced at release.
4. **Template repository** — product repo marked as a GitHub template; this repo becomes one instance of it, pulling updates manually.

**Resolution.** Option 3, decided 2026-10-10 in
[[DR-031-product-export-via-allow-list-script|DR-031]]: one repository stays;
`_system/scripts/new-project.sh` exports the product from an explicit allow-list
(`new` creates a fresh wiki, `sync` refreshes method files in an existing one),
driven by the `new-project` skill and tested by
`_system/scripts/test-new-project.sh`. The boundary is enforced at export time
only; project-flavoured prose inside product files remains ISS-018's concern.
