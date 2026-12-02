# Proposal: stereotypes for every type

A worked example for [meta#77](https://github.com/systems42-org/meta/issues/77)
and [DR-044](../../../wiki/decisions/DR-044-types-and-stereotypes-hold-the-rules-templates-hold-only-the-page.md).
Nothing here is live yet: the lint, the workflows, the dashboard and sync
still read the current files. The folders mirror where the files would go.
DR-044 is the decision; this folder shows what it looks like.

## The idea

A **type** says what all its pages share. A **stereotype** extends one type
and adds its own fields, rules and template. Today's FR notations (agile, use
case, EARS, prose) and the stereotypes of goal, domain term and deployment
node become one concept.

- **One level only.** A stereotype extends a type, never another stereotype.
- **The page chooses** its stereotype in the `stereotype:` field. On FR pages
  this field replaces `notation:`.
- **A page only where there is something to say.** A stereotype gets a page
  when it brings fields, rules, guidance or a template. A value that only
  classifies, such as the deployment node's `host`, stays a value of the
  `stereotype` field, explained in the field's `doc:`.
- **Shared fields stay on the type.** A field several stereotypes need names
  them: `{name: attributes, …, stereotypes: [entity, value-object, sum-type]}`.
  A field only one stereotype needs is on that stereotype's page.
- **Required and default.** The `stereotype` field's `required:` says whether
  a page must have one; `default-stereotype:` on the type page names the
  product's default, and `default_stereotypes:` in `wiki.yaml` the project's.
- **Levels belong to a stereotype.** Only the FR stereotypes have them.
- **A type can be open.** `stereotypes-open: true` (today only FR) lets a
  project add its own stereotypes, in the same form as the product's, under
  `custom/stereotypes/` and `custom/templates/<language>/`.

## How a page is put together

A script, `new-page.py`, assembles the empty page; agents always use it. The
files under [assembled/](assembled/) were made with a prototype of it.

- **Frontmatter:** the type template's keys, without shared fields that do
  not apply to this stereotype, then the stereotype template's keys. The
  `stereotype:` key gets the stereotype's name.
- **Body:** the stereotype template replaces the type template's body. Where
  it writes `<!-- super -->`, the type's body is inserted, like `super()` in a
  Java constructor. Without a stereotype template, the type template applies
  alone.
- **Levels:** text before the first `<!-- levels: … -->` marker appears on
  every page; a block runs to the next marker or the end. `super` stands
  before the first levels marker.
- **Placeholders and variables:** `{…}` is a placeholder the agent replaces or
  deletes, only in the body and never nested (as in MADR). `{{title}}`,
  `{{date}}` and `{{id}}` are variables the script fills; the examples show
  them unfilled. Templates have no other comments than the two markers.

| Page | Type body | Stereotype body | Result |
|---|---|---|---|
| Vision | Impact, Open points | Title, Vision, then `<!-- super -->` | [assembled/goal-vision.md](assembled/goal-vision.md) |
| Entity | Title, Definition, In context, Distinguish from | `<!-- super -->`, then Identity, Attributes, Invariants | [assembled/domain-term-entity.md](assembled/domain-term-entity.md) |
| Plain term | the same | no stereotype | [assembled/domain-term-plain.md](assembled/domain-term-plain.md): no `parent`, `attributes`, `relationships` |
| Use case (kite) | none | the whole body, levels markers | [assembled/functional-requirement-use-case.md](assembled/functional-requirement-use-case.md): Preconditions, Trigger and Special requirements dropped |

## What goes where

| File | Holds | Language |
|---|---|---|
| `_system/metamodel/types/type.<type>.md` | fields all pages share, rules, the explanation of the method | English only |
| `_system/metamodel/stereotypes/stereotype.<type>.<stereotype>.md` | the stereotype's own fields, rules, levels, the explanation of the method | English only |
| `_system/templates/<language>/template.<type>.md` | what ends up on the page, with placeholders | one copy per language |
| `_system/templates/<language>/template.<type>.<stereotype>.md` | the stereotype's own keys and its body; required if it declares fields | one copy per language |
| `custom/stereotypes/…`, `custom/templates/<language>/…` | a project's own stereotypes, in the same form | the project's |

A template's path follows from this naming rule and the project's language, so
metamodel pages name no template path.

## Naming rule

`<construct>.<name>.md`, and for a stereotype `<construct>.<type>.<stereotype>.md`.
The dot separates the segments; hyphens stay inside names (`domain-term`,
`use-case`). Construct names are written out: `type`, `stereotype`, `relation`,
`framework`, `projection`, `rule`, `template`. Filenames stay unique, so
wikilinks such as `[[stereotype.goal.vision]]` resolve (tested in Obsidian,
see [link-test.md](link-test.md)). In frontmatter, metamodel pages refer to
each other by `name:` (`extends: goal`); in prose, wikilinks are fine. The
anchors keep their names (`[[PAM]]`).

## What the check verifies

Points 20 to 27 of DR-044, in short: every stereotype page extends a type and
is a value of that type's `stereotype` field (a value without a page is
reported as a classification); a stereotype with fields has a template;
template keys match the declared fields; a field's `stereotypes:` names real
values; `super` appears once, in a stereotype template, before any levels
marker; levels markers name declared levels; templates hold no other comments
and no nested or frontmatter placeholders. Inspect checks the pages: fields
outside their stereotype, and placeholders left behind.

## Migration

`migrate-stereotypes` renames `notation:` to `stereotype:`, removes empty keys
that no longer belong to a page (such as `metric:` on a vision), moves
`default_notation` to `default_stereotypes:`, splits project notations into
page and template, and deletes the old files. It is the metamodel's next
version step (0.5 as of today); the dashboard supports only the new version
and names the migration for an older one. [pages/](pages/README.md) shows
four real pages after it.

## Left out of this example

- Domain term `value-object` and `sum-type`, the FR stereotypes `agile`,
  `ears` and `prose`, and the deployment node's values.
- The script itself; only a prototype made the assembled pages.

## Files in this example

- Goal: [type.goal.md](_system/metamodel/types/type.goal.md),
  [stereotype.goal.vision.md](_system/metamodel/stereotypes/stereotype.goal.vision.md),
  [stereotype.goal.objective.md](_system/metamodel/stereotypes/stereotype.goal.objective.md),
  [template.goal.md](_system/templates/en/template.goal.md),
  [template.goal.vision.md](_system/templates/en/template.goal.vision.md),
  [template.goal.objective.md](_system/templates/en/template.goal.objective.md)
- Domain term: [type.domain-term.md](_system/metamodel/types/type.domain-term.md),
  [stereotype.domain-term.entity.md](_system/metamodel/stereotypes/stereotype.domain-term.entity.md),
  [template.domain-term.md](_system/templates/en/template.domain-term.md),
  [template.domain-term.entity.md](_system/templates/en/template.domain-term.entity.md)
- Functional requirement: [type.functional-requirement.md](_system/metamodel/types/type.functional-requirement.md),
  [stereotype.functional-requirement.use-case.md](_system/metamodel/stereotypes/stereotype.functional-requirement.use-case.md),
  [template.functional-requirement.md](_system/templates/en/template.functional-requirement.md),
  [template.functional-requirement.use-case.md](_system/templates/en/template.functional-requirement.use-case.md)
- A relation for the link test: [relation.related.md](_system/metamodel/relations/relation.related.md)
