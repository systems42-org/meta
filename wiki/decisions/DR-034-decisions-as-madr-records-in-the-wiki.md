---
id: DR-034
type: decision-record
title: "Decisions are MADR records in the wiki, and only real decisions qualify"
status: accepted
created: 2026-10-17
updated: 2026-12-03
sources: ["[[SRC-007-team-meeting-2026-10-12]]"]
related: ["[[FR-009-decision-records]]", "[[DT-005-decision-record]]", "[[ISS-018-several-adrs-are-requirements-in-disguise]]", "[[CON-003-systems42-is-built-with-systems42]]", "[[CON-005-ubiquitous-language-is-english]]", "[[DR-031-product-export-via-allow-list-script]]", "[[STK-006-it-management]]"]
tags: [decision-record]
aliases: []
kind: architecture
decided: 2026-10-17
decision-makers: [Peter Gerstbach]
consulted: []
informed: []
amends: ["[[DR-031-product-export-via-allow-list-script]]"]
superseded-by: []
---

# Decisions are MADR records in the wiki, and only real decisions qualify

> follows [[MADR]]

## Context and Problem Statement

Until now, decisions were Nygard-format ADRs in `_system/adr/`: files without
frontmatter, outside the wiki layer, so they carried no status lifecycle, no
`sources:` and no typed links, and the dashboard needed a separate parser for
them. The rule that fed them, "every structural decision" plus "never invent
fields without an ADR", let standing rules, field additions and renames into the
log ([[ISS-018-several-adrs-are-requirements-in-disguise|ISS-018]]). The team
meeting of 2026-10-12 ([[SRC-007-team-meeting-2026-10-12|SRC-007]]) decided to
merge architecture and business decisions into one category, *Decisions*, in
the Commons area ([[FR-009-decision-records|FR-009]]). Open were the storage
place, the IDs, what becomes of the existing ADRs, and the wording of the rule.

Because Systems42 is built with itself
([[CON-003-systems42-is-built-with-systems42|CON-003]]), a decision about
Systems42's schema is a decision about the system this wiki specifies.

## Decision Drivers

- One register for all decisions, with the graph, provenance and status every
  other page has.
- A spawned project must not inherit Systems42's own decision history as if it
  were its own, nor have its links resolve into it.
- The rule must stop non-decisions from entering the register.

## Considered Options

1. **Two registers:** a new `wiki/decisions/` for the specified system, and
   `_system/adr/` kept as the wiki's schema history.
2. **One register in `wiki/decisions/`**, holding every decision about
   Systems42, the schema included; what ships to a new project is the product
   (schema, templates, workflows, code), not the decisions behind it.
3. **One register in `_system/adr/`** with a `kind` field added, kept outside the
   wiki layer.

## Decision Outcome

Chosen option: **2, one register in `wiki/decisions/`**, because in this
repository every decision is a decision about Systems42, and a fourth kind
(`method`) next to the three agreed ones would be needed only by option 3.

1. **Content type *Decision record*:** `wiki/decisions/`, IDs `DR-NNN`, shape per
   [[MADR]] (MADR 4.x). Context and Problem Statement, Considered Options and
   Decision Outcome are mandatory; Decision Drivers, Confirmation, Pros and Cons
   and More Information are optional. Fields `kind` (architecture | business |
   undefined), `decided`, and the optional `decision-makers`, `consulted`,
   `informed` (names of people, not stakeholder links), plus `amends`,
   `superseded-by` and `aliases`.
2. **Migration 1:1 by number:** ADR-NNNN becomes DR-NNN with `aliases:
   [ADR-NNNN]`, so the append-only log and old commit messages still resolve.
   Records that are not decisions leave gaps; numbers are never reused, and new
   decisions start at DR-034. ADR-0005 became
   [[CON-005-ubiquitous-language-is-english|CON-005]]; ADR-0010, 0017, 0029 and
   0030 became `CHANGELOG.md` entries; ADR-0015 lives on in the
   [[story-mapping]] anchor; ADR-0020 described a predecessor project, not
   Systems42, and was dropped (git history keeps it). ADR-0026 also came from
   that project but shaped Systems42's context-diagram projection (`tier:`,
   short labels, the flow table), so it stays as
   [[DR-026-context-diagram-captured-as-drawn|DR-026]]. [[DR-001-record-architecture-decisions|DR-001]] is
   superseded by this record. Missing options in migrated records read "Not
   recorded at the time".
3. **The hardened rule:** a record qualifies only if it is cross-cutting,
   expensive to reverse, and a real choice among named alternatives. A standing
   rule or wanted capability is a requirement, even when it was arrived at by
   deciding; field additions, renames and naming conventions are changelog
   entries; a change to a content type's meaning or a projection needs a DR.
   When unsure, ask. Stated in `CLAUDE.md` and as the [[MADR]] checklist.
4. **Decisions do not ship.** A new project starts with an empty
   `wiki/decisions/` and inherits no records; this amends
   [[DR-031-product-export-via-allow-list-script|DR-031]] §2 and its amendment
   limiting the takeover to 0001–0003. Product files that people or the agent
   read (`CLAUDE.md`, templates, anchors, workflows, skills, `docs/`) cite no
   decision; where a rule depended on a citation, the rule is now stated in
   place. Code and script comments, and `CHANGELOG.md`, may cite `DR-NNN` as
   plain text for Systems42 developers.
   A project spawned earlier still has `_system/adr/`; `sync` refuses it
   until `new-project.sh migrate-decisions` has moved its own ADRs to
   `wiki/decisions/` with their numbers and dropped the inherited 0001-0003
   (human, 2026-10-17, after review).
5. **Dashboard:** decisions are section C7 *Decisions* in Commons, filterable by
   kind; the Architecture area's A6 is gone.

### Consequences

- Good: decisions join the graph, carry provenance and status, and are found in
  one place; the dashboard reads them like every other type.
- Good: a spawned project's decision IDs cannot collide with Systems42's, and
  its agent follows rules stated in the product instead of pointers it cannot
  open.
- Bad: a spawned project loses the "why" behind the method; method changes are
  made here, where the records are, and come back through `harvest`.
- Bad: the decisions of this repository live among the requirements of the
  product, so the export allow-list must keep `wiki/` out, as it already does.

### Confirmation

`_system/scripts/test-new-project.sh` checks that a new project gets an empty
`wiki/decisions/` and that no shipped Markdown contains a `[[DR-` link. Inspect
applies the [[MADR]] checklist advisorily.

## More Information

Decided in a grilling session with the human on 2026-10-17. The
`decision-makers`, `consulted` and `informed` fields were taken from MADR on
the human's request; the motivation is governance in enterprise settings
([[STK-006-it-management|STK-006]]).
