---
id: ISS-024
type: issue
title: Meta repo needs structural and content cleanup before starter-kit extraction
status: open
created: 2026-12-05
updated: 2026-12-05
sources: []
related: ["[[ISS-006-separate-product-from-project-content]]", "[[DR-031-product-export-via-allow-list-script]]", "[[CON-003-systems42-is-built-with-systems42]]", "[[DT-002-starter-kit]]", "[[GOAL-001-systems42-vision]]", "[[CTX-001-systems42-scope]]"]
tags: [issue, structure, content, starter-kit]
severity: major
kind: gap
category: orga
raised-by: "[[STK-008-founders-and-maintainers]]"
owner: "[[STK-008-founders-and-maintainers]]"
resolved: null
---

# Meta repo needs structural and content cleanup before starter-kit extraction

**What's unresolved.** The meta repository has two distinct problems that must be
addressed before it can serve as the basis for a clean starter-kit extraction.
[[ISS-006-separate-product-from-project-content|ISS-006]] resolved the *mechanism*
for extraction (allow-list export script, [[DR-031-product-export-via-allow-list-script|DR-031]]),
but the underlying structural and content issues remain.

## Problem 1: Structure (cohesion and coupling)

The directory structure — which is the architecture of the future starter kit — is
not ideal in terms of cohesion and coupling, although everything needed so far is
contained somewhere. Specific concerns:

- `docs/` mixes methodology reference (`methods/`, `patterns/`, `sections/`) with
  product development work (`superpowers/plans/`, `superpowers/specs/`).
- `_system/` conflates two concerns: the wiki engine (workflows, scripts, metamodel)
  and the methodological standards (anchors). In a starter kit, users would customize
  anchors but should not touch the engine.
- `custom/` is the right idea (project-specific overrides) but underdeveloped relative
  to what a starter kit would need (only `notations/` exists).

## Problem 2: Content (systems42 vs. meta)

The requirements captured in the wiki often refer to systems42 itself, not to the
requirements for meta. This starts at the top: [[GOAL-001-systems42-vision|GOAL-001]]
captures the vision for systems42-the-product, and [[CTX-001-systems42-scope|CTX-001]]
defines the scope of systems42, not of this project. The goals, stakeholders, and
context describe systems42-the-product, not meta-the-project.

This means meta cannot demonstrate the method cleanly, because the requirements do
not match the thing being built. A visitor looking at meta as a starter-kit example
would be confused about what is the product and what is the method.

## Stakeholder input

> Meta is the github-repository, to "drink our own champagne." It is a draft for
> the starter-kit (including all tools to develop products in an AI-assisted way).
> We — as systems42-dev-team — use it to capture our own requirements and
> architecture of systems42 (therefore it is called "meta"). It is our
> experimentation lab, to find out what is needed for the systems42-approach of
> spec-driven development.
>
> TODO: clean up structure first, and then correct the content.
>
> Open question: How do we plan to "extract" the starter kit from meta? (i.e. get
> rid of all the aspects that are in meta only because of our experiments)?

**Affects.** [[GOAL-001-systems42-vision|GOAL-001]] (vision is for the wrong subject),
[[CTX-001-systems42-scope|CTX-001]] (context/scope is for the wrong subject),
[[DT-002-starter-kit]] (the kit inherits the structural problems),
[[CON-003-systems42-is-built-with-systems42|CON-003]] (the constraint that meta
dogfoods the method makes this harder to untangle).

**Context / evidence.** [[ISS-006-separate-product-from-project-content|ISS-006]]
resolved the export mechanism ([[DR-031-product-export-via-allow-list-script|DR-031]]),
but the content itself was out of scope. The stakeholder's observation (2026-12-05)
is that both structure *and* content need cleanup, in that order, before extraction
produces a usable result.

**Options.**
1. **Structure first, content second** — Reorganize directories for better cohesion
   (separate engine from method, split docs from product planning, flesh out custom/),
   then rewrite the requirements content to describe meta-the-project rather than
   systems42-the-product. — Clean sequencing, but the content rewrite is large.
2. **Dual-identity wiki** — Keep systems42 requirements as-is but add a parallel set
   of meta-specific goals, context, and stakeholders, clearly tagged. — Preserves
   existing work, but doubles the content and may confuse.
3. **Clean break** — Archive the current systems42 content under `raw/`, bootstrap
   meta's own requirements from scratch, treat the existing content as a captured
   source. — Most honest, but discards refined content.

**Resolution.** *(To be filled when resolved.)*
