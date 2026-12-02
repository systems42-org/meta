---
id: DR-044
type: decision-record
title: Types and stereotypes hold the rules, templates hold only the page
status: draft
created: 2026-12-01
updated: 2026-12-02
sources: []
related: ["[[DT-027-metamodel]]", "[[DT-013-requirement-notation]]", "[[BB-002-metamodel]]", "[[BB-003-metamodel-check]]", "[[BB-004-product-export-and-sync]]", "[[FR-042-carry-method-changes-into-derived-projects]]", "[[FR-017-define-consistency-rules-as-checkable-guardrails]]"]
tags: [decision-record]
aliases: []
kind: architecture
decided: 2026-12-02
decision-makers: [Peter Gerstbach]
consulted: []
informed: [Gernot Starke]
drivers: ["[[QR-006-every-fact-in-one-place]]", "[[QR-007-understandable-for-maintainers]]", "[[QR-009-translatable]]", "[[QR-010-small-agent-context]]", "[[FR-041-check-the-metamodel-for-consistency]]"]
amends: ["[[DR-035-explicit-metamodel]]", "[[DR-038-functional-requirement-notations-and-levels]]"]
superseded-by: []
---

# Types and stereotypes hold the rules, templates hold only the page

> follows [[MADR]]

## Context and Problem Statement

[[DR-035-explicit-metamodel|DR-035]] made the [[DT-027-metamodel|metamodel]] explicit, but left the templates hand-written with "the prose the agent writes from". Today a type's fields are stated on its type page and again in its template, and the guidance for writing a page is spread over template comments and headings. A translator would have to work through that guidance to find the text a page shows.

Goal and domain term have stereotypes, but nothing says which fields or sections belong to which one; template comments say it in prose. Functional requirements solve the same problem differently: since [[DR-038-functional-requirement-notations-and-levels|DR-038]] a notation extends the FR type with its own fields, levels and page body. [meta#77](https://github.com/systems42-org/meta/issues/77) asks how types, templates, stereotypes and notations should relate.

## Decision Drivers

- Each fact is stated once ([[QR-006-every-fact-in-one-place|QR-006]]).
- A maintainer finds what a type or stereotype is and what its page looks like at a predictable place ([[QR-007-understandable-for-maintainers|QR-007]]).
- The method is easy to translate ([[QR-009-translatable|QR-009]]).
- An agent loads only what its task needs ([[QR-010-small-agent-context|QR-010]]).
- The consistency check can verify what the metamodel declares ([[FR-041-check-the-metamodel-for-consistency|FR-041]]).

## Considered Options

The decision has four parts. Each part had its own options, numbered by part: 1a, 1b, and so on.

**1. Rules and templates**

- **1a** Move the templates under `_system/` and keep the guidance in them (#77 option A).
- **1b** Merge the template into the type page, one file per type (#77 option B).
- **1c** Keep both files with separate jobs: the metamodel page holds the rules, the template holds only the page.
- **1d** Option 1c, and derive the template's frontmatter from the metamodel page's fields (#77 option C).

**2. Stereotypes**

- **2a** Markers in the type's one template (`<!-- stereotypes: vision -->`) and a stereotype list on each field of the type page (#77).
- **2b** One concept for stereotypes and notations: a stereotype is a page that extends one type with its own fields, rules and template.

**3. File names**

- **3a** Keep `<prefix>-<name>.md` with today's mixed prefixes (`type-`, `rel-`, `fw-`, `proj-`, `rule-`, `notation-`).
- **3b** Folders instead of prefixes, e.g. `stereotypes/goal/vision.md`.
- **3c** `<construct>.<name>.md`, with the construct written out and the dot as separator.

**4. Facts stated in both directions**

- **4a** One side holds the fact, the other is derived, e.g. the values of a type's `stereotype` field from the stereotypes' `extends:`.
- **4b** Both sides may hold the fact where an agent or the dashboard reads it there, and the check verifies that they agree.

## Decision Outcome

Chosen options: **1c, 2b, 3c and 4b**.

### Rules and templates (option 1c)

The rules are stated once and the template stays small enough to translate by copying it. An agent writing a page loads the metamodel pages of its type and stereotype and their templates. The metamodel pages exist only in English, so this context does not grow with languages.

1. **The type page says what all pages of a type share:** fields, rules, and the explanation of the method, such as why a section is projected or how the types relate. That explanation moves out of template comments and headings.
2. **A template holds what ends up on a page, and placeholders in `<…>`.** A placeholder says what belongs in its section, in what form, and when the section is left out, so that an agent finds what it needs to fill a section right where it fills it. Every placeholder is replaced or deleted when the page is written. A template has no other comments, except the two assembly markers `<!-- super -->` (point 11) and `<!-- levels: … -->`, which keeps the block that follows it only on pages of the named levels. Placeholders are translated with the template, so an agent writing in another language is led by hints in that language.
3. **Frontmatter keys stay English in every template.** They are keys, not content.
4. **The templates move from `_templates/` to `_system/templates/en/`.** That answers the original question of #77, why templates sit at the top level. How a project selects its language, and further language folders, are decided with [meta#65](https://github.com/systems42-org/meta/issues/65).

### Stereotypes (option 2b)

5. **A stereotype extends exactly one type**, never another stereotype. Its metamodel page names the type in `extends:` and adds its own fields, rules and guidance. A stereotype that declares fields has its own template. One without fields may have none; its pages then use the type template alone.
6. **Today's notations become the stereotypes of the functional requirement.** The `notation` construct is renamed `stereotype`. Levels stay a property of a stereotype; only the FR stereotypes have them. Rules follow the rename: `applies_to: {notation: …}` becomes `applies_to: {stereotype: …}`.
7. **A page chooses its stereotype in the `stereotype:` field.** On FR pages this replaces `notation:`.
8. **A type says whether a stereotype is required** and which one is the default. Every goal is a vision or an objective, and every FR has a stereotype. A domain term without a stereotype is a plain term, and a deployment node may name one of `environment`, `host`, `container` and `service`. Every stereotype a type lists gets its own page, even one without fields of its own, such as `value-object` or `host`; such a page holds only its meaning and guidance.
9. **A project chooses its own default per type** in `wiki.yaml` under `default_stereotypes:`, e.g. `functional-requirement: agile`. It replaces `default_notation`.
10. **A type can be open.** An open type lets a project add its own stereotypes under `custom/stereotypes/`, which replaces `custom/notations/`. Today only the FR type is open. Sync never touches a project's stereotypes. A project stereotype may keep its template embedded in its one file, written in the project's language, so existing project notations need no split. The migration (point 23) moves them once; after that, sync leaves project stereotypes alone again. On an open type, `stereotype:` accepts the product's stereotypes and the project's.
11. **A page is assembled from both templates.** Its frontmatter is the type template's keys, then the stereotype template's keys. A stereotype template holds only the stereotype's own fields; the `stereotype:` key belongs to the type and gets the stereotype's name. The stereotype template's body replaces the type template's body. Where it contains `<!-- super -->`, the type's body is inserted there, like `super()` in a Java constructor. Without a stereotype, the type template applies alone.

### File names (option 3c)

12. **Every metamodel file and template is named `<construct>.<name>.md`,** a stereotype `<construct>.<type>.<stereotype>.md`: `type.goal.md`, `stereotype.goal.vision.md`, `relation.parent.md`, `framework.req42.md`, `projection.goal-tree.md`, `rule.fr-traces-to-goal.md`, `template.goal.vision.md`. Hyphens stay inside names.
13. **The anchors keep their names.** They are named after the standard and cited as `[[PAM]]` across the wiki.
14. **In frontmatter, metamodel pages refer to each other by name, not by wikilink.** `extends: goal` and `stereotype-default: agile` use the `name:` of the target page. In prose, wikilinks stay the rule. A name survives a file rename, and a template's name repeats in every language folder, so a wikilink to it would be ambiguous.

### Facts in both directions (option 4b)

An agent writing a page loads only the type page, the stereotype page and their templates (point 1). A fact it needs there must be on those pages, or it has to search the metamodel for it, which smaller models do unreliably. The metamodel is small and changed only by maintainers, so a second copy costs little once the check guards it.

15. **In the metamodel, a fact may be stated on both sides** where an agent or the dashboard reads it on that side. The check verifies that both sides agree. The `values:` of a type's `stereotype` field list its stereotypes, next to each stereotype's `extends:`. A type has no separate `stereotypes:` list, which would repeat the field's values on the same page (metamodel 0.3).
16. **Wiki pages keep one direction.** A page stores the forward link, e.g. `parent:` or `goal:`; the reverse is a projection. Captures change pages often, and a second copy there would have to be kept in step on every change.

### What the consistency check verifies

17. Every stereotype extends an existing type.
18. The `values:` of a type's `stereotype` field name exactly the product stereotypes that extend it. Every other fact stated on both sides agrees too, e.g. a type's `block:` and the framework's `types:` for that block.
19. A stereotype that declares fields has a template. One without fields and without a template is a plain classification; it is allowed and reported as a note.
20. A type template's keys are its type's fields and the required universal fields; it may add the optional ones, such as `aliases`. A type with `universal: false` has no universal fields. A stereotype template's keys are only the stereotype's own fields. No key appears in both.
21. `<!-- super -->` appears at most once, and only in a stereotype template.
22. Every `<!-- levels: … -->` marker names only levels its stereotype declares, so a misspelled level cannot drop a section unnoticed.

Whether a page in a project uses a field outside its stereotype is checked by Inspect ([[FR-017-define-consistency-rules-as-checkable-guardrails|FR-017]]), not by this check.

### Migration of existing projects

23. **One migration, `migrate-stereotypes`, carries a project over** ([[FR-042-carry-method-changes-into-derived-projects|FR-042]]). It follows the existing migrations of `new-project.sh`: sync refuses a project that still needs it and names the command, and the migration leaves its changes uncommitted for the project to review. It
    - renames `notation:` to `stereotype:` on every FR page;
    - is preceded by `migrate-requirements` where a project still has FR pages from before DR-038. Those carry `stereotype: epic | feature | story`, which held the level. `migrate-requirements` recognises them by these values, not by the key alone, because after this migration every FR page carries `stereotype:`;
    - replaces `default_notation` in `wiki.yaml` with `default_stereotypes:`, keeping the project's value for `functional-requirement`;
    - moves `custom/notations/<name>.md` to `custom/stereotypes/` and sets `construct: stereotype` and `extends: functional-requirement`; the body with its level markers stays unchanged;
    - deletes `_templates/` and the metamodel files under their old names, which sync would otherwise leave behind.
24. **The dashboard makes a hard cut.** The release that reads the new layout reads only the new layout. On a project that is not migrated, it names `migrate-stereotypes` instead of reading old and new side by side. This holds while Systems42 has no users outside the founders' projects; once it does, a change of this kind needs a transition period.
25. **The change is delivered in three steps:** first meta (metamodel, templates, check and migration), then a dashboard release, then the migration in each project. A project that missed earlier migrations runs those first.

### Consequences

- Good: one concept and one mechanism for goal, domain term and functional requirement. A maintainer learns it once.
- Good: everything about a stereotype is on one page, and the check can verify it from the declarations.
- Good: a new language is a translated copy of the templates; the metamodel pages stay English.
- Good: file names are unique and unambiguous, so wikilinks such as `[[stereotype.goal.vision]]` resolve (tested in Obsidian, 2026-12-01).
- Good: an agent finds a type's stereotypes on the type page, without searching the metamodel.
- Bad: more files. Goal and domain term get one metamodel page per stereotype, and a template for each that changes the page.
- Neutral: project stereotypes keep the one-file layout of today's project notations, so they differ from the product's split.
- Bad: the frontmatter keys are still in two places, the metamodel page and the template. The check keeps them in step. Option 1d would remove this; it is left for later.
- Bad: renames across the product: `notation:` on every FR page, `default_notation`, `custom/notations/`, all metamodel file names. The dashboard reads the old prefixes and `notation:` in its Python, Go and Swift code and needs a matching change. Existing projects need one sync migration ([[FR-042-carry-method-changes-into-derived-projects|FR-042]]).
- Bad: the word *stereotype* now also names what [[DT-013-requirement-notation|DT-013]] calls a requirement notation. The term and the FR pages that use it follow the rename.

### Confirmation

The consistency check passes with the points above, and no template contains a comment other than the two assembly markers.

## Pros and Cons of the Options

- **Option 1a** is a path rename only and answers where templates live. But the explanation of the method stays spread over template comments and headings, every translation would copy it, and agents leave such comments on the pages they write.
- **Option 1b** has one file per type. But a translation would copy the whole type page, rules and guidance included.
- **Option 1d** states the keys once, but makes templates generated files; possible later.
- **Option 2a** needs no new construct and keeps a type's page shape in one template. But a stereotype is spread over two places: fields are bound on the type page, sections by markers in the template. The check cannot tell a misplaced section marker from a correct one, and every language copy repeats the markers. A second mechanism would sit next to the notations.
- **Option 3a** changes nothing. But `-` both ends the prefix and joins words, so `stereotype-domain-term-entity` does not show where the type ends, and the prefixes are written out in some places and shortened in others.
- **Option 3b** needs no prefixes. But Obsidian resolves wikilinks by file name, so `[[goal]]` or `[[vision]]` would be ambiguous. That is why [[DR-035-explicit-metamodel|DR-035]] introduced the prefixes.
- **Option 4a** states each fact once. But an agent writing a page would have to search all stereotype pages to learn which stereotypes a type has.

## More Information

Discussed on [meta#77](https://github.com/systems42-org/meta/issues/77) and [meta#65](https://github.com/systems42-org/meta/issues/65), building on the discussion in Munich. A worked example with goal, domain term and use case, each also shown assembled, is in `docs/proposals/stereotypes/`.

Amends [[DR-035-explicit-metamodel|DR-035]]: templates no longer carry the prose the agent writes from (its "Neutral" consequence), the construct `notation` becomes `stereotype`, and file names follow point 12. Amends [[DR-038-functional-requirement-notations-and-levels|DR-038]]: a notation is now an FR stereotype, and its template is a file of its own.

Not part of this decision: other metamodel keys whose names mislead, e.g. `block` (req42 calls them sections), a rule's `source`, and bare `DR-NNN` citations in shipped metamodel pages. They are collected for a separate change in [meta#140](https://github.com/systems42-org/meta/issues/140).
