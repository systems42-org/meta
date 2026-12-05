---
name: resolve
description: >
  Resolve an open Issue with the human: read the Issue and its linked pages,
  present the unresolved choice and consequences, let the human decide, then
  apply the decision to the affected wiki pages and close the Issue. The third
  Systems42 loop — Inspect finds, Resolve decides. Use when the human wants
  to work through open Issues, or when a capture or inspect surfaces a question
  that needs a human decision before work can continue.
---

**When to invoke.** Use this skill when the human picks an Issue to resolve, or when
you encounter an open Issue that blocks further capture or inspect work. The human
always starts a resolve — never resolve an Issue on your own initiative.

## Steps

Follow `_system/workflows/resolve.md`:

1. **Read** the Issue (`wiki/issues/ISS-NNN-...`) and every page it links.
   Summarize the unresolved choice and its consequences concisely.

2. **Ask the human** for the decision. Present the options from the Issue page.
   Do not choose a side or edit pages before the human answers. For each option,
   state the implication clearly.

3. **Identify affected pages.** Which requirement, architecture, or domain-term
   pages does the answer change? Before changing any FR with
   `delivery: implemented` or `partial`, warn that the implementation claim will
   be checked for drift and may become `outdated`.

4. **Apply the decision.** Update the affected page(s):
   - Set `updated:` to today.
   - Link the decision rationale where appropriate.
   - Update any diagrams whose `shows:` includes a changed page, in the same
     commit.
   - Do not automatically restore a prior delivery value after a typo or
     editorial correction — the human must review the diff and explicitly confirm
     the meaning did not change.

5. **Close the Issue.** Set `status: resolved` (or `wontfix` when the human
   decides not to act). Fill in the **Resolution** section with what was decided
   and why. Link a decision record (`DR-NNN`) if one resulted.

6. **Commit** as `Resolve: <issue title> (ISS-NNN)` and report the changed pages
   and any remaining open questions.

## Language

The ubiquitous language is English (see the **Language** convention in
`AGENTS.md`). You may discuss in any language, but every page you write or
update is captured **in English.**

## Red flags

- You edited a page before the human answered → revert; the human decides.
- The Issue was closed without filling in its **Resolution** → go back and add it.
- A decision record was filed for something that fails the three tests in
  AGENTS.md (cross-cutting, expensive to reverse, genuine alternatives) → it
  should be a requirement or changelog entry instead.
