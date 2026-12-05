---
name: operate
description: >
  Day-to-day operation of a Systems42 specification wiki: orient in the vault,
  produce reports (open issues, coverage, stakeholder matrix, traceability,
  glossary), and handle requests that don't map to a specific loop skill.
  Use when the user asks about the wiki's state ("what open issues do we have",
  "requirements coverage", "stakeholder matrix", "trace goals to stories",
  "glossary"), when no specific loop skill matches, or when the agent needs
  to locate and orient in the vault for the first time.
---

# Operate

The catch-all for working with a Systems42 specification wiki when no specific
loop skill applies. Its two jobs: **orient** the agent in the vault, and
**report** on the wiki's state.

For the named loops, use their dedicated skills: **capture**, **inspect**,
**resolve**, **implement**, **recover**. Each has its own workflow in
`_system/workflows/`. This skill handles everything else.

## 1. Orient — locate the vault and read its schema

1. Find the vault root (the directory containing `AGENTS.md`, `raw/`, `wiki/`,
   `_templates/`, `_system/`). Walk up from the working directory if needed.
2. **Read the vault's `AGENTS.md`** — it is authoritative for structure, content
   types, ID scheme, and conventions. If this skill and `AGENTS.md` ever
   disagree, `AGENTS.md` wins.
3. Skim `_system/index.md` for the current content catalog.

If no vault exists and the user wants one, use the **new-project** skill.

## 2. Report — derive a view on demand

Produce whatever the user asks for, e.g.:
- **Open issues** — read `wiki/issues/`, filter on `status: open`, group by
  severity or type.
- **Coverage** — which Agile features lack stories; which use cases lack an
  acceptance path.
- **Stakeholder matrix** — influence × interest from `wiki/stakeholders/`.
- **Traceability** — trace a stakeholder's goals down to stories, or a building
  block's drivers up to quality requirements.
- **Glossary** — the domain terms, optionally filtered by bounded context or
  stereotype.
- **Quality scenarios** — the Q42 scenarios from `wiki/quality-requirements/`.

File a lasting report back as a wiki page when the user asks for one; otherwise
give it in chat.

## Language

The ubiquitous language is English (see the **Language** convention in
`AGENTS.md`). Converse in any language; write every page in English.
