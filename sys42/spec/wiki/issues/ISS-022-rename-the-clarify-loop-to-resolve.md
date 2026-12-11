---
id: ISS-022
type: issue
title: Should the Clarify loop be renamed to Resolve?
status: resolved
created: 2026-11-30
updated: 2026-12-01
sources: []
related: ["[[DT-020-resolve]]", "[[DT-004-inspect]]", "[[DT-003-capture]]", "[[ACT-003-resolve]]", "[[FR-028-resolve-open-issues-with-the-ai]]", "[[ISS-008-clarify-loop-is-referenced-but-undefined]]", "[[ISS-018-several-adrs-are-requirements-in-disguise]]", "[[STK-008-founders-and-maintainers]]"]
tags: [issue, naming]
severity: minor
kind: ambiguity
category: method
raised-by: "[[STK-008-founders-and-maintainers]]"
owner: "[[STK-008-founders-and-maintainers]]"
resolved: 2026-12-01
---

# Should the Clarify loop be renamed to Resolve?

**What's unresolved.** The name "Clarify" does not set the third loop apart
from [[DT-004-inspect|Inspect]]. Inspect's definition ends "adds every finding
to the list of Issues for humans to clarify", which reads as if Clarify were
more checking. What [[DT-020-resolve|Resolve]] does is different: a human
decides an open Issue, and the AI applies the answer to the spec. Should the
loop be renamed to **Resolve**?

**Affects.** [[DT-020-resolve|DT-020]] (title, file name, definition);
[[DT-004-inspect|DT-004]] and [[DT-003-capture|DT-003]], which name the loop;
[[ACT-003-resolve|ACT-003]]; [[FR-028-resolve-open-issues-with-the-ai|FR-028]];
`_system/workflows/clarify.md` and the workflows that point to it; the website
systems42.org, which shows Clarify as one of the loops.

**Context / evidence.** Raised by the human on 2026-11-30, after
[[DT-004-inspect|DT-004]]'s definition was linked to
[[DT-020-resolve|DT-020]]. Nobody runs the loop yet, so a rename costs no
migration of existing projects. Of the names considered, "Decide" collides
with decision records, "Refine" with the `refines` hierarchy, and "Curate"
with the human's role on `raw/`. "Resolve" matches the Issue status
`resolved`, which the loop sets; the loop can also end in `wontfix`. A pure
rename is a `CHANGELOG.md` entry, not a decision record
([[ISS-018-several-adrs-are-requirements-in-disguise|ISS-018]], item 6).

**Options.**
1. Rename Clarify to **Resolve** — "Inspect finds, Resolve decides". "Clarify"
   stays as an alias on the domain term. The term sits close to the status
   `resolved`, and the definition has to say the loop can also end in
   `wontfix`.
2. Keep **Clarify** — no change. The overlap with Inspect stays, and the
   definitions have to carry the distinction.

**Tracking.** [meta#75](https://github.com/systems42-org/systems42/issues/75)
holds the migration plan.

**Resolution.** Option 1, decided at the team meeting in Munich on
2026-11-30 ([meta#75](https://github.com/systems42-org/systems42/issues/75#issuecomment-7286026033)):
the loop is called **Resolve**. [[DT-020-resolve|DT-020]],
[[ACT-003-resolve|ACT-003]] and [[FR-028-resolve-open-issues-with-the-ai|FR-028]]
keep their IDs under new titles and file names, with the old names as
aliases. `_system/workflows/clarify.md` became `resolve.md`, and a stub under
the old name points to it for one release, so links in projects created from
Systems42 keep working until they are fixed. The dashboard and the website
follow in their own repositories.
