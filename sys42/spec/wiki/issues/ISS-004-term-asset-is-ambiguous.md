---
id: ISS-004
type: issue
title: The term "asset" is ambiguous
status: resolved
created: 2026-10-07
updated: 2026-12-09
sources: ["[[SRC-003-assets-and-team]]"]
related: ["[[STK-008-founders-and-maintainers]]", "[[GOAL-001-systems42-vision]]", "[[req42]]"]
tags: [issue]
severity: minor
kind: ambiguity
raised-by: "[[STK-008-founders-and-maintainers]]"
resolved: 2026-12-09
---

# The term "asset" is ambiguous

**What's unresolved.** "Asset" is a first-class section in [[req42]]
(section 09), but the word is used for several different things in and around
this wiki. There is no glossary entry fixing its meaning.

**Affects.** [[SRC-003-assets-and-team|SRC-003]] (titled "Assets & Team"),
[[GOAL-001-systems42-vision|GOAL-001]] (req42/arc42 named as foundation),
[[STK-008-founders-and-maintainers|STK-008]]; the `raw/assets/` folder;
[[DR-024-graphical-brand-requirements|DR-024]].

**Context / evidence.** Meanings currently in play:
1. **req42 section 09 "Assets" (Betriebsmittel & Personal)** — budget, time, staff,
   infrastructure given to the Product Owner (<https://github.com/Hruschka/req42-framework>).
   Marked *out of scope* for this vault (`_system/anchors/req42.md`).
2. **Intellectual foundations** — req42 and arc42 as existing resources Systems42
   builds on; the human calls these assets in the req42 sense (2026-10-07).
3. **Brand / binary assets** — logos, fonts, images in `raw/assets/` ([[DR-024-graphical-brand-requirements|DR-024]]).
4. Common usage in software (digital assets, IT asset management, …).

Raised at the request of the human during the capture of SRC-003.

**Options.**
1. Glossary term "Asset" = req42 section 09 meaning only; rename the other uses (e.g. "brand files", "foundations").
2. Glossary term with explicit senses (req42 asset vs. brand asset), each qualified wherever used.
3. Avoid the bare word entirely in wiki content; always use a qualified term.

**Resolution.**
Decided by the human on 2026-12-01, close to option 3: the type for req42
block 09 is called **resource** (`RES-NNN`, `wiki/resources/`), matching the
section title R4 Resources & Team(s). Wiki content avoids the bare word
"asset". `raw/assets/` keeps its name. Applied by
[meta#100](https://github.com/systems42-org/systems42/issues/100) and merged in [meta#187](https://github.com/systems42-org/systems42/pull/187).
