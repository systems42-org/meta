---
id: ISS-001
type: issue
title: Which open-source license does Systems42 use?
status: resolved
created: 2026-10-07
updated: 2026-12-02
sources: ["[[SRC-002-visions-and-goals]]"]
related: ["[[CON-002-open-source]]", "[[DT-002-starter-kit]]"]
tags: [issue]
severity: minor
kind: gap
raised-by: agent
resolved: 2026-12-02
---

# Which open-source license does Systems42 use?

**What's unresolved.** [[CON-002-open-source|CON-002]] fixes that Systems42 is
open source, but no license has been chosen.

**Affects.** [[CON-002-open-source|CON-002]], [[DT-002-starter-kit|GLO-002]].

**Context / evidence.** The human deferred this explicitly during the capture of
[[SRC-002-visions-and-goals|SRC-002]] (2026-10-07). Note that the req42 material
the method builds on is CC BY-SA 4.0 (see [[req42]]), which may constrain
licensing of derived method content.

**Options.**
1. Permissive (MIT / Apache-2.0) for code, CC BY 4.0 for method content — maximum adoption.
2. Copyleft for method content (CC BY-SA 4.0, aligned with req42) plus a permissive code license.
3. One copyleft license for everything — keeps derivatives open, may hinder corporate adoption.

**Resolution.** Option 2, decided by the human on 2026-12-02: MIT for code,
CC BY-SA 4.0 for method content, because req42's ShareAlike clause applies to
content derived from it. The files are in place: `LICENSE` states the split by
folder, `LICENSE-MIT` and `LICENSE-CC-BY-SA-4.0` hold the licence texts, and
`ABOUT-SYSTEMS42.md` carries the attribution that a new project gets, as
arc42's "About arc42" does. Copyright holder: systems42 contributors (human
decision, 2026-12-02). Closed by [meta#85](https://github.com/systems42-org/systems42/issues/85).
