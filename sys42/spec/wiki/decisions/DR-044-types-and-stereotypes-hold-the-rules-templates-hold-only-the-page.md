---
id: DR-044
type: decision-record
title: Types and stereotypes hold the rules, templates hold only the page
status: accepted
created: 2026-12-01
updated: 2026-12-12
sources: []
related: ["[[DT-027-metamodel]]", "[[DT-013-requirement-stereotype]]", "[[QR-006-every-fact-in-one-place]]", "[[BB-002-metamodel]]", "[[BB-003-metamodel-check]]", "[[BB-004-product-export-and-sync]]", "[[FR-042-carry-method-changes-into-derived-projects]]", "[[FR-017-define-consistency-rules-as-checkable-guardrails]]"]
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

Goal and domain term have stereotypes, but nothing says which fields or sections belong to which one; template comments say it in prose. Functional requirements solve the same problem differently: since [[DR-038-functional-requirement-notations-and-levels|DR-038]] a notation extends the FR type with its own fields, levels and page body. [meta#77](https://github.com/systems42-org/systems42/issues/77) asks how types, templates, stereotypes and notations should relate.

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
- **1c** Keep both files with separate jobs: the metamodel page holds the rules, the template holds only the page, and a script assembles the empty page from them.
- **1d** Option 1c, and derive the template's frontmatter from the metamodel page's fields (#77 option C).
- **1e** Option 1c, and the script builds the frontmatter from the field declarations at assembly time, so templates hold only a body.

**2. Stereotypes**

- **2a** Markers in the type's one template (`<!-- stereotypes: vision -->`) and a stereotype list on each field of the type page (#77).
- **2b** One concept for stereotypes and notations: a stereotype is a page that extends one type with its own fields, rules and template. A value that brings none of these stays a plain value of the `stereotype` field.
- **2c** Option 2b, but a value that only classifies goes into a field of its own, e.g. `kind:` on the deployment node, so that `stereotype:` always has a page.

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

The rules are stated once and the template stays small enough to translate by copying it. The metamodel pages exist only in English, so an agent's context does not grow with languages.

1. **The type page says what all pages of a type share:** fields, rules, and the explanation of the method, such as why a section is projected or how the types relate. That explanation moves out of template comments and headings.
2. **A template holds what ends up on a page, with placeholders and variables.**
    - A **placeholder** `{…}` says what belongs in its section, in what form, and when the section is left out, so that an agent finds what it needs right where it fills it. The agent replaces or deletes every placeholder. Placeholders stand only in the body, are never nested, and text in backticks or code blocks is never one. This follows [[MADR]]; angle brackets are not used, because Markdown reads `<target group>` as an HTML tag and hides it.
    - A **variable** `{{title}}`, `{{date}}` or `{{id}}` is filled by the script (point 5), as in Obsidian's templates.
    - A template has no comments, except the assembly markers `<!-- super -->` and `<!-- levels: … -->` (points 13 and 14).
    - Placeholders are translated with the template, so an agent writing in another language is led by hints in that language.
3. **Frontmatter keys stay English in every template.** They are keys, not content.
4. **The templates move from `_templates/` to `_system/templates/<language>/`** (today `sys42/method/templates/<language>/`, [[DR-049-systems42-lives-in-one-visible-sys42-folder-with-method-spec|DR-049]]), English first. That answers the original question of #77, why templates sit at the top level. A template's path follows from the naming rule (point 15) and the project's language, so metamodel pages name no template path. How a project selects its language is decided with [meta#65](https://github.com/systems42-org/systems42/issues/65).
5. **A script assembles the empty page,** e.g. `new-page.py goal vision` or `new-page.py functional-requirement use-case --level kite`. It applies points 13 and 14, fills the variables and leaves only placeholders. Agents always use it; they never assemble a page by hand. The check, the tests and the worked example use the same script.

### Stereotypes (option 2b)

6. **A stereotype extends exactly one type**, never another stereotype. Its metamodel page names the type in `extends:` and adds its own fields, rules, guidance and template. A stereotype gets a page only when it brings one of these. A value that brings none, such as the deployment node's `environment`, `host`, `container` and `service`, stays a plain value of the `stereotype` field, with its meaning in the field's `doc:`. It gets a page when it first needs one, and the pages using it stay as they are.
7. **A field shared by several stereotypes stays on the type** and names them: `{name: attributes, kind: structured-list, stereotypes: [entity, value-object, sum-type]}`. A field that only one stereotype needs is declared on that stereotype's page. A field without `stereotypes:` applies to every page of the type.
8. **Today's notations become the stereotypes of the functional requirement.** The `notation` construct is renamed `stereotype`. Levels stay a property of a stereotype; only the FR stereotypes have them. Rules follow the rename: `applies_to: {notation: …}` becomes `applies_to: {stereotype: …}`.
9. **A page chooses its stereotype in the `stereotype:` field.** On FR pages this replaces `notation:`.
10. **The type's `stereotype` field says whether a stereotype is required,** with `required:` like any other field, and the type page names the default in `default-stereotype:`. Every goal is a vision or an objective, and every FR has a stereotype. A domain term without a stereotype is a plain term.
11. **A project chooses its own default per type** in `sys42/sys42.yaml` under `default_stereotypes:`, e.g. `functional-requirement: agile`. It replaces `default_notation`.
12. **A type can be open.** An open type (`stereotypes-open: true`, today only FR) lets a project add its own stereotypes. They have the same form as the product's: `custom/stereotypes/stereotype.<type>.<name>.md` and `custom/templates/<language>/template.<type>.<name>.md`, mirroring `_system/`. Sync never touches them. On an open type, `stereotype:` accepts the product's values and the project's.
13. **A page is assembled from both templates.** Its frontmatter is the type template's keys, without the shared fields whose `stereotypes:` do not name this stereotype, then the stereotype template's keys. The `stereotype:` key belongs to the type and gets the stereotype's name. The stereotype template's body replaces the type template's body; where it contains `<!-- super -->`, the type's body is inserted, like `super()` in a Java constructor. Without a stereotype template, the type template applies alone.
14. **Levels cut a stereotype template into blocks.** Text before the first `<!-- levels: … -->` marker appears on every page. A block runs from its marker to the next marker or the end; a part that belongs on every level after a narrower block gets a marker that names all levels. `<!-- super -->` stands before the first levels marker, so the type's body appears on every level.

### File names (option 3c)

15. **Every metamodel file and template is named `<construct>.<name>.md`,** a stereotype `<construct>.<type>.<stereotype>.md`: `type.goal.md`, `stereotype.goal.vision.md`, `relation.parent.md`, `framework.req42.md`, `projection.goal-tree.md`, `rule.fr-traces-to-goal.md`, `template.goal.vision.md`. Hyphens stay inside names.
16. **The anchors keep their names.** They are named after the standard and cited as `[[PAM]]` across the wiki.
17. **In frontmatter, metamodel pages refer to each other by name, not by wikilink.** `extends: goal` and `default-stereotype: agile` use the `name:` of the target page. In prose, wikilinks stay the rule. A name survives a file rename, and a template's name repeats in every language folder, so a wikilink to it would be ambiguous.

### Facts in both directions (option 4b)

An agent writing a page loads the type page, the stereotype page and the assembled page. A fact it needs there must be on those pages, or it has to search the metamodel for it, which smaller models do unreliably. The metamodel is small and changed only by maintainers, so a second copy costs little once the check guards it.

18. **In the metamodel, a fact may be stated on both sides** where an agent or the dashboard reads it on that side. The check verifies that both sides agree. The `values:` of a type's `stereotype` field list its stereotypes, next to each stereotype page's `extends:`. A type has no separate `stereotypes:` list, which would repeat the field's values on the same page (metamodel 0.3).
19. **Wiki pages keep one direction,** unless a relation declares its reverse as stored. A page stores the forward link, e.g. `parent:` or `goal:`, and the reverse is a projection; `related` and the provenance pair `sources`/`ingested-pages` keep storing both sides, as their relation pages say. Captures change pages often, and a second copy there would have to be kept in step on every change.

### What the consistency check verifies

20. Every stereotype page extends an existing type.
21. The `values:` of a type's `stereotype` field name every product stereotype page that extends it. A value without a page is a plain classification and is reported as a note. Every other fact stated on both sides agrees too, e.g. a type's `block:` and the framework's `types:` for that block.
22. A stereotype page that declares fields has a template. On a type without a body of its own, such as the functional requirement, every stereotype has a template, in every language folder.
23. A type template's keys are its type's fields and the required universal fields; it may add the optional ones, such as `aliases`. A type with `universal: false` has no universal fields. A stereotype template's keys are only the stereotype's own fields. No key appears in both.
24. A field's `stereotypes:` names only values of its type's `stereotype` field.
25. `<!-- super -->` appears at most once, only in a stereotype template, and before its first levels marker.
26. Every `<!-- levels: … -->` marker names only levels its stereotype declares, so a misspelled level cannot drop a section unnoticed.
27. A template has no comments other than the assembly markers, and no placeholder in its frontmatter or nested in another.

Inspect checks the pages themselves ([[FR-017-define-consistency-rules-as-checkable-guardrails|FR-017]]): a field outside the page's type and stereotype, and a placeholder left on a written page.

### Migration of existing projects

28. **One migration, `migrate-stereotypes`, carries a project over** ([[FR-042-carry-method-changes-into-derived-projects|FR-042]]). It follows the existing migrations of `new-project.sh`: sync refuses a project that still needs it and names the command, and the migration leaves its changes uncommitted for the project to review. It
    - renames `notation:` to `stereotype:` on every FR page;
    - is preceded by `migrate-requirements` where a project still has FR pages from before DR-038. Those carry `stereotype: epic | feature | story`, which held the level. `migrate-requirements` recognises such a page by one of these values together with a missing `level:`, which a migrated page always has; a page it cannot classify stays as it is for review;
    - removes empty keys that belong neither to a page's type nor to its stereotype, such as `metric:` on a vision; a filled one stays for Inspect to report;
    - replaces `default_notation` in `wiki.yaml` with `default_stereotypes:`, keeping the project's value for `functional-requirement`;
    - stops before any change when a project has its own notations in `custom/notations/` or the older `_system/notations/`, and names them. No project had one when the migration was written, so it does not carry them over; a project that has one creates the stereotype page and template of point 12 by hand;
    - rewrites links to metamodel files under their old names to the new names from a table of old and new names: wikilinks such as `[[notation-use-case]]` or `[[rel-goal]]`, and Markdown links and repository URLs to the files; the check reports any such link left;
    - deletes `_templates/` and the metamodel files under their old names, which sync would otherwise leave behind. Before it changes any file, it applies sync's check for uncommitted and Git-ignored files to this list, and stops and names the paths if one would be lost, since Git could not bring it back;
    - sets `dashboard_version` in `wiki.yaml` to the first dashboard release that reads the new layout, since sync leaves a project's pin alone.

    A delivered FR keeps its delivery state. `delivery.py` compares a page with its delivery baseline as the migration would have rewritten it, so the migration's own changes are no drift, and any other change still is. This holds for every stereotype, including a `partial` use case.
29. **The change is the metamodel's next version step** (0.5 as of today, see `metamodel-version.md`), and the dashboard makes a hard cut on it. The dashboard release that reads the new layout supports only the new version; for an older one, its warning names `migrate-stereotypes`. It does not read old and new side by side. This holds while Systems42 has no users outside the founders' projects; once it does, a change of this kind needs a transition period.
30. **The change is delivered in three steps:** first meta (metamodel, templates, script, check and migration), then a dashboard release, then the migration in each project. The worked example in `docs/proposals/stereotypes/` is removed before the first step is merged, so it never reaches a project. A project that missed earlier migrations runs those first. A project that keeps its own rules in `AGENTS.md`, such as language rules, has them in `custom/conventions.md` before its step, since sync replaces `AGENTS.md`; [meta#142](https://github.com/systems42-org/systems42/issues/142) added that file, and sync never touches it.

### Consequences

- Good: one concept and one mechanism for goal, domain term, deployment node and functional requirement, for the product's stereotypes and a project's. A maintainer learns it once.
- Good: everything a stereotype adds is on its page, and the check can verify it from the declarations.
- Good: an agent gets one assembled page with placeholders where it writes, and the mechanical part cannot go wrong.
- Good: a new language is a translated copy of the templates; the metamodel pages stay English.
- Good: file names are unique and unambiguous, so wikilinks such as `[[stereotype.goal.vision]]` resolve (tested in Obsidian, 2026-12-01).
- Good: an agent finds a type's stereotypes on the type page, without searching the metamodel.
- Bad: more files. A stereotype that brings fields, rules or a body gets a metamodel page and usually a template.
- Bad: a script to maintain, which every harness must be able to run.
- Bad: the frontmatter keys are still in two places, the metamodel page and the template. The check keeps them in step. Option 1d would remove this; it is left for later.
- Bad: renames across the product: `notation:` on every FR page, `default_notation`, `custom/notations/`, all metamodel file names and the placeholders in every template. The dashboard reads the old prefixes and `notation:` in its Python, Go and Swift code and needs a matching change. Existing projects need one migration ([[FR-042-carry-method-changes-into-derived-projects|FR-042]]).
- Bad: the word *stereotype* now also names what [[DT-013-requirement-stereotype|DT-013]] calls a requirement notation. The term and the FR pages that use it follow the rename.

### Confirmation

The consistency check passes with points 20 to 27, and the script assembles every combination of type, stereotype and level in the worked example. A small local model then captures one representative source: the method files it loads stay within the budget of [[QR-010-small-agent-context|QR-010]], and the pages it writes have their required fields, the sections of their level and no placeholder left.

## Pros and Cons of the Options

- **Option 1a** is a path rename only and answers where templates live. But the explanation of the method stays spread over template comments and headings, every translation would copy it, and agents leave such comments on the pages they write.
- **Option 1b** has one file per type, as discussed in Munich. But a template inside the type page could only be translated through an ID for every text, not as a translated copy.
- **Option 1d** states the keys once, but makes templates generated files; possible later.
- **Option 1e** states the keys once without generated files, and translators maintain only bodies. It needs defaults for every field in its declaration; possible later, once the script exists.
- **Option 2a** needs no new construct and keeps a type's page shape in one template. But a stereotype is spread over two places: fields are bound on the type page, sections by markers in the template. The check cannot tell a misplaced section marker from a correct one, and every language copy repeats the markers. A second mechanism would sit next to the notations. Its scoped fields are kept in point 7.
- **Option 2c** keeps the word *stereotype* for values that change a page. But UML and arc42 call the deployment node's kinds stereotypes, and a value that later gains fields would have to move from `kind:` to `stereotype:` on every page that uses it.
- **Option 3a** changes nothing. But `-` both ends the prefix and joins words, so `stereotype-domain-term-entity` does not show where the type ends, and the prefixes are written out in some places and shortened in others.
- **Option 3b** needs no prefixes. But Obsidian resolves wikilinks by file name, so `[[goal]]` or `[[vision]]` would be ambiguous. That is why [[DR-035-explicit-metamodel|DR-035]] introduced the prefixes.
- **Option 4a** states each fact once. But an agent writing a page would have to search all stereotype pages to learn which stereotypes a type has.

## More Information

Discussed on [meta#77](https://github.com/systems42-org/systems42/issues/77) and [meta#65](https://github.com/systems42-org/systems42/issues/65), building on the discussion in Munich. A worked example with goal, domain term and use case, each also shown assembled, and real pages after the change are in `docs/proposals/stereotypes/`.

Amends [[DR-035-explicit-metamodel|DR-035]]: templates no longer carry the prose the agent writes from (its "Neutral" consequence), the construct `notation` becomes `stereotype`, and file names follow point 15. Amends [[DR-038-functional-requirement-notations-and-levels|DR-038]]: a notation is now an FR stereotype, and its template is a file of its own.

Open for [meta#65](https://github.com/systems42-org/systems42/issues/65): type pages carry `label_de`, a translated text on an otherwise English page. Metamodel 0.4 gave every page an optional `translations:` map for its title ([meta#143](https://github.com/systems42-org/systems42/issues/143)); the metamodel pages could use the same instead of `label_de`.

Not part of this decision: other metamodel keys whose names mislead, e.g. `block` (req42 calls them sections), a rule's `source`, and bare `DR-NNN` citations in shipped metamodel pages. They are collected for a separate change in [meta#140](https://github.com/systems42-org/systems42/issues/140).
