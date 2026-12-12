---
id: ISS-018
type: issue
title: Several ADRs are requirements or conventions in disguise, and the ADR rule is too soft
status: resolved
created: 2026-10-09
updated: 2026-11-19
sources: ["[[SRC-007-team-meeting-2026-10-12]]"]
related: ["[[DR-001-record-architecture-decisions]]", "[[CON-005-ubiquitous-language-is-english]]", "[[DR-034-decisions-as-madr-records-in-the-wiki]]", "[[CON-001-human-decides-agent-proposes]]", "[[FR-009-decision-records]]", "[[DT-005-decision-record]]", "[[DR-004-semantic-anchors]]"]
tags: [issue]
severity: major
kind: gap
raised-by: agent
resolved: 2026-10-17
---

# Several ADRs are requirements or conventions in disguise, and the ADR rule is too soft

**What's unresolved.** Two independent reviews (two different LLMs, one a
code review of the whole repo, one a dedicated ADR audit with the explicit
brief "be strict and skeptical") classified all 31 records in
`_system/adr/` against the question *what makes a record an architecture
decision*. Both arrived at the same verdict for six ADRs: they are **not
architecture decisions** but standing requirements, conventions, or renames
that were routed through the ADR gate. The ADR log is drifting toward a
general changelog, diluting what "architecture decision" means. The open
question is twofold: what to do with the six records, and how to harden the
rule that let them in.

**Affects.** The ADR log's credibility as a decision record
([[DR-001-record-architecture-decisions|DR-001]]); the CLAUDE.md convention
"Never invent fields not in the template without recording an ADR", which
mechanically produces field-addition ADRs; and the wiki's own
self-modelling, since this vault is the product's reference instance
([[CON-003-systems42-is-built-with-systems42|CON-003]]).

**The six ADRs both reviews independently judged as not ADRs.** For each:
what it actually is, and why it fails the test. The common test, applied by
both reviews: a record qualifies as an ADR only if it is **cross-cutting**,
**expensive to reverse**, and a **choice among alternatives with named
consequences** — Nygard's "hard to change" criterion plus an explicit
options comparison.

1. **ADR-0005 (ubiquitous language is English)**, now [[CON-005-ubiquitous-language-is-english|CON-005]] — a **standing policy
   rule** ("every requirement page is written in English"), not a decision
   record. Reversal cost is near zero for this starter vault (the wiki
   pages can be re-issued in another language before real sources arrive);
   it has no alternatives section; and most of its body is an essay about a
   predecessor ADR plus a "Note" urging readers to supersede it — policy
   prose, not Context/Decision/Consequences. It is a per-project *setting*
   and belongs in `_system/wiki.yaml` or, as a norm, in a Constraint.
   (Most-arguable of the six: translating a *populated* wiki later is
   costly — but that cost argues for recording the setting somewhere
   durable, not for calling it architecture.)

2. **ADR-0010 (`aliases:` field on the stakeholder template)** — a **schema
   field addition**: one optional frontmatter field. Trivially reversible
   (delete the field; empty = no alias, so no migration either way), no
   alternatives weighed, affects one template's shape rather than the
   system's structure. It is in the ADR log only because the CLAUDE.md rule
   routes every template-field change through an ADR.

3. **ADR-0015 (backlog naming convention)** — a **naming/style convention**:
   epic and feature titles are noun phrases, story and use-case titles are
   verb phrases. Enforcement is explicitly advisory, migration explicitly
   zero ("no `FR-…` instances yet"). A style rule with citations is a
   convention to be anchored (like the story-mapping anchor it already
   lives in), not an architectural choice. Both reviews note the body even
   concedes its own enforcement is "advisory … never block".

4. **ADR-0017 (`lane:` field on the functional-requirement template)** — a
   **schema field addition**: one field with three enum values, whose
   "Alternatives considered" section exists but concludes a single field
   is enough. Reversal = remove the field; the migration list is
   bookkeeping. Same gating cause as ADR-0010.

5. **ADR-0029 (rename ingest → capture)** — a **terminology rename** of one
   workflow file and its log prefix. Nothing structural changed: the ADR
   itself documents that storage vocabulary (`raw/ingested/`,
   `ingested-pages:`, `status: ingested`) was deliberately left unchanged,
   proving the decision's small blast radius. Renames are cheap to reverse
   and compare no design alternatives; the record is useful history, but it
   is changelog material, not architecture. (It also buries a genuinely
   new workflow step — "normalise the input to clean markdown" — inside a
   rename.)

6. **ADR-0030 (rename audit → inspect)** — same class: a pure rename with
   the script name explicitly left as-is; a deviation question (auto-fixing
   mechanical findings) deferred rather than decided. Changelog, not
   architecture.

**Context / evidence.**

- The root cause both reviews identified independently: **two gating rules
  admit non-architectural change.** (a) [[DR-001-record-architecture-decisions|DR-001]] mandates a record for
  "every *structural* decision" — but "structural" has stretched to cover
  any template, naming or workflow edit. (b) CLAUDE.md: *"Never invent
  fields not in the template without recording an ADR"* — which
  mechanically converts every template-field addition into an ADR (0010,
  0017). [[DR-002-content-type-taxonomy|DR-002]]/0004/0011 add that new types, anchors and method layers
  are "ADR-worthy", pulling further borderline content in.
- Secondary cause: the repo has **no lighter channel** for changelog-style
  records, so amendments, renames and field additions accumulate in the
  ADR log because there is nowhere else to write them down durably.
- Both reviews also flagged, beyond the six: requirement *fragments* buried
  inside otherwise valid ADRs (e.g. 0004's advisory-enforcement policy,
  0021's "every format spec carries an example" rule, 0018's standing
  modelling conventions) — same disease, milder symptom; they stay out of
  scope here but argue for the same remedy.
- Method note: the two verdict sets agreed on these six exactly; they
  differed only on borderline cases (0002, 0004, 0012, 0020, 0025), which
  are *not* listed here precisely because agreement is the evidence bar.

**Options.**

1. **Relabel, don't rewrite (minimal)** — mark the six ADRs with a status
   note ("convention/policy record, not an architecture decision") and
   leave the files as history. Cheap, but the ADR log keeps diluting as the
   pattern continues.
2. **Harden the rule, redirect the flow (recommended by both reviews)** —
   amend [[DR-001-record-architecture-decisions|DR-001]] to state the three-part test explicitly (cross-cutting,
   hard to reverse, alternatives weighed), and replace CLAUDE.md's
   "never invent fields without an ADR" with a lighter requirement:
   template-field and naming changes are recorded in a schema changelog
   (e.g. `_system/CHANGELOG.md`); an ADR is required only when a change
   alters a content type's *meaning* or its projections. Conventions
   (0015) move to the anchor/`CLAUDE.md` layer; the language setting
   (0005) moves to `wiki.yaml`.
3. **Full re-filing** — physically move the six out of `_system/adr/` into
   their proper homes. Cleanest end state, but breaks the numbering and
   every inbound link; only worth it together with the ISS-017 ID-mechanism
   decision, not before.

**Recommendation (put to the human for decision).** Adopt **option 2**:
make the ADR rule *harder* — a record in `_system/adr/` must pass all
three tests (cross-cutting, expensive to reverse, choice among
alternatives with consequences); anything else — field additions, naming
conventions, renames, per-project settings — is recorded in a lightweight
schema changelog or in the schema layer itself. The six affected ADRs stay
as historical records but are annotated, and [[DR-001-record-architecture-decisions|DR-001]] is amended (or
superseded) with the narrowed definition so future captures file
correctly.

**Progress (2026-10-13).** The team meeting of 2026-10-12
([[SRC-007-team-meeting-2026-10-12|SRC-007]]) decided:
- ADRs and business decisions merge into one category, *Decisions*, typed
  architecture / business / undefined, in the Commons area —
  [[FR-009-decision-records|FR-009]], [[DT-005-decision-record|GLO-005]].
- The existing ADRs are reviewed and, where they are really requirements,
  turned into requirements.
- The ADR rule is hardened **in the same change that ships FR-009**, not
  before (human, 2026-10-13) — recorded as an acceptance criterion there. The
  wording of the rule (option 2 above) is settled then.
- Candidate for that review, beyond the six: [[DR-004-semantic-anchors|DR-004]].
  The meeting confirmed the semantic anchor library (SMART, PAM, …) and "the
  LLM already knows these terms, they need not be re-explained" as
  requirements; both already exist, so they were not captured as new pages but
  move out of the ADR when it is reviewed.

**Resolution (2026-10-17).** Resolved with [[FR-009-decision-records|FR-009]]
in one change, as decided in a grilling session with the human and recorded in
[[DR-034-decisions-as-madr-records-in-the-wiki|DR-034]]:
- Decisions are a wiki content type, `wiki/decisions/`, `DR-NNN`, in the
  [[MADR]] shape; `_system/adr/` is gone. ADR-NNNN kept its number as DR-NNN
  (`aliases: [ADR-NNNN]`).
- The six records this Issue named were re-filed: ADR-0005 →
  [[CON-005-ubiquitous-language-is-english|CON-005]] (a constraint, not
  `wiki.yaml`); ADR-0010, 0017, 0029, 0030 → `CHANGELOG.md` entries; ADR-0015
  → the [[story-mapping]] anchor, where the convention already lived. ADR-0020
  described a predecessor project and was dropped. ADR-0001 is superseded by
  DR-034. ADR-0004 stays a decision ([[DR-004-semantic-anchors|DR-004]]).
- The rule is hardened as option 2 proposed: the three tests, standing rules as
  requirements, field additions and renames as changelog entries, and "ask when
  unsure" — in `CLAUDE.md` (**Decisions**) and the [[MADR]] checklist.
- Left for an inspect run (human, 2026-10-17): requirement fragments inside
  valid decisions, e.g. DR-025 and DR-032, which are half
  UI requirements. (Both were retired on 2026-11-19: their requirements are
  in systems42-dashboard, see [[SRC-036-dashboard-requirements-one-home]].)
