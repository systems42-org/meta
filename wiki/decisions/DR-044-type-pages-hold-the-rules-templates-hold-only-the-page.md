---
id: DR-044
type: decision-record
title: Type pages hold the rules, templates hold only the page
status: draft
created: 2026-12-01
updated: 2026-12-01
sources: []
related: ["[[DT-027-metamodel]]", "[[BB-002-metamodel]]", "[[BB-003-metamodel-check]]", "[[FR-042-carry-method-changes-into-derived-projects]]"]
tags: [decision-record]
aliases: []
kind: architecture
decided: 2026-12-01
decision-makers: [Peter Gerstbach]
consulted: []
informed: [Gernot Starke]
drivers: ["[[QR-006-every-fact-in-one-place]]", "[[QR-007-understandable-for-maintainers]]", "[[QR-009-translatable]]", "[[QR-010-small-agent-context]]", "[[FR-041-check-the-metamodel-for-consistency]]"]
amends: ["[[DR-035-explicit-metamodel]]"]
superseded-by: []
---

# Type pages hold the rules, templates hold only the page

> follows [[MADR]]

## Context and Problem Statement

[[DR-035-explicit-metamodel|DR-035]] made the [[DT-027-metamodel|metamodel]] explicit, but left the templates hand-written with "the prose the agent writes from". Today a type's fields are stated on its type page and again in its template, and the guidance for writing a page is spread over template comments and headings. A stereotype can change what a page needs, but nothing says which fields or sections belong to which stereotype. A translator would have to work through the guidance to find the text a page shows. [meta#77](https://github.com/systems42-org/meta/issues/77) asks how types, templates, stereotypes and notations should relate.

## Decision Drivers

- Each fact is stated once ([[QR-006-every-fact-in-one-place|QR-006]]).
- A maintainer finds a type's rules and page at a predictable place ([[QR-007-understandable-for-maintainers|QR-007]]).
- The method is easy to translate ([[QR-009-translatable|QR-009]]).
- An agent loads only what its task needs ([[QR-010-small-agent-context|QR-010]]).

## Considered Options

1. Move the templates under `_system/` and keep the guidance in them (#77 option A).
2. Merge the template into the type page, one file per type (#77 option B).
3. Keep both files with separate jobs: the type page holds the rules, the template holds only the page.
4. Option 3, and derive the template's frontmatter from the type page's fields (#77 option C).

## Decision Outcome

Chosen option: **3**, because it states every rule once, and keeps the template small enough to translate by copying it. An agent writing a page loads the type page and one template. The type page exists only in English, so this context does not grow with languages.

1. **The type page says what a type is:** its fields, rules, stereotypes and all guidance for writing a page. Guidance in template comments or headings moves there.
2. **The template holds only what ends up on a page:** the frontmatter keys, headings and placeholder text. No guidance and no meta information.
3. **Fields and template sections can be bound to a stereotype.** The type page declares the binding for fields. The template marks a stereotype's sections with a language-neutral marker, as notation files already mark levels.
4. **Frontmatter keys stay English in every template.** They are keys, not content.
5. **The consistency check compares the template to its type page** and flags a field or section used outside its stereotype, and a stereotype that changes neither fields nor sections ([[FR-041-check-the-metamodel-for-consistency|FR-041]]).

6. **The templates move from `_templates/` to `_system/templates/en/<type>.md`.** That answers the original question of #77, why templates sit at the top level. Sync migrates existing projects to the new path.

How a project selects its language, and further language folders, are decided with [meta#65](https://github.com/systems42-org/meta/issues/65).

### Consequences

- Good: a new language is a translated copy of the templates; the type pages stay English.
- Good: a field rule changes in one place; the check names every template that disagrees.
- Bad: the frontmatter keys are still in two places, the type page and the template. The check keeps them in step (option 4 would remove this, but is left for later).
- Bad: existing projects need a migration through sync ([[FR-042-carry-method-changes-into-derived-projects|FR-042]]).

### Confirmation

The consistency check passes, and no template contains guidance comments.

## Pros and Cons of the Options

- **Option 1** is a path rename only and answers where templates live. But it keeps the guidance spread over template comments and headings, and every translation would copy that guidance.
- **Option 2** has one file per type, but a translation would copy the whole type page, rules and guidance included.
- **Option 4** states the keys once, but makes templates generated files; possible later.

## More Information

Discussed on [meta#77](https://github.com/systems42-org/meta/issues/77) and [meta#65](https://github.com/systems42-org/meta/issues/65). Amends point 4 and the "Neutral" consequence of [[DR-035-explicit-metamodel|DR-035]]: templates no longer carry the prose the agent writes from.
