# Proposal: stereotypes for every type

A worked example for [meta#77](https://github.com/systems42-org/meta/issues/77)
and [DR-044](../../../wiki/decisions/DR-044-types-and-stereotypes-hold-the-rules-templates-hold-only-the-page.md).
Nothing here is live yet: the lint, the workflows, the dashboard and sync
still read the current files. The folders mirror where the files would go.

## The idea

A **type** says what all its pages share. A **stereotype** inherits from one
type and adds its own fields, rules and template. Today's FR notations
(agile, use case, EARS, prose) and the stereotypes of goal and domain term
become one concept.

- **One level only.** A stereotype extends a type, never another stereotype.
- **The page chooses** its stereotype in the `stereotype:` field. On FR pages
  this field replaces `notation:`.
- **A type says whether a stereotype is required.** Every goal is a vision or
  an objective, and every FR has a stereotype. A domain term without one is a
  plain term and uses the type's template alone.
- **Levels belong to a stereotype.** Only the FR stereotypes have them (epic,
  feature, story; kite, sea, fish).
- **A type can be open.** `stereotypes-open: true` lets a project add its own
  stereotypes under `custom/stereotypes/`. Today only FR is open. Sync never
  touches a project's stereotypes.

## How a page is put together

- **Frontmatter:** the type template's keys, then the stereotype template's
  keys.
- **Body:** the stereotype template replaces the type template's body. Where
  it writes `<!-- super -->`, the type's body is inserted, like `super()` in a
  Java constructor.
- **Without a stereotype:** the type template alone.

The three cases in this example:

| Page | Type body | Stereotype body | Result |
|---|---|---|---|
| Vision | Impact, Open points | Title, Vision, then `<!-- super -->` | [assembled/goal-vision.md](assembled/goal-vision.md) |
| Entity | Title, Definition, In context, Distinguish from | `<!-- super -->`, then Identity, Attributes, Invariants | [assembled/domain-term-entity.md](assembled/domain-term-entity.md) |
| Use case | none | the whole body, no `super` | the template itself |

## What goes where

| File | Holds | Language |
|---|---|---|
| `_system/metamodel/types/type.<type>.md` | fields all pages share, rules, guidance | English only |
| `_system/metamodel/stereotypes/stereotype.<type>.<stereotype>.md` | the stereotype's own fields, rules, levels, guidance | English only |
| `_system/templates/en/template.<type>.md` | only what ends up on the page | one copy per language |
| `_system/templates/en/template.<type>.<stereotype>.md` | the same, for the stereotype | one copy per language |

Templates carry no guidance. An agent writing a vision loads the type page,
the vision's stereotype page and the two templates. The metamodel pages exist
only in English, so this context does not grow with languages.

## Naming rule

`<construct>.<name>.md`, and for a stereotype `<construct>.<type>.<stereotype>.md`.
The dot separates the segments; hyphens stay inside names (`domain-term`,
`use-case`). Construct names are written out: `type`, `stereotype`, `relation`,
`framework`, `projection`, `rule`, `template`. Filenames stay unique, so
wikilinks such as `[[stereotype.goal.vision]]` resolve (tested in Obsidian,
see [link-test.md](link-test.md)).

The anchors (`_system/anchors/PAM.md` and so on) keep their names: they are
named after the standard and cited as `[[PAM]]` across the wiki.

## What the consistency check can then check

- Every stereotype extends an existing type, and every value in a type's
  `stereotypes:` list has a stereotype page.
- A stereotype without its own fields and without its own template is
  reported as a plain classification.
- A template's keys are the type's fields, plus the stereotype's fields for a
  stereotype template.
- A `<!-- super -->` marker appears at most once, and only in a stereotype
  template.

Whether a page in a project uses a field outside its stereotype is checked by
Inspect ([FR-017](../../../wiki/functional-requirements/FR-017-define-consistency-rules-as-checkable-guardrails.md)), not by this check.

## Renames this brings

| Today | Then |
|---|---|
| `_templates/<type>.md` | `_system/templates/en/template.<type>.md` |
| `_system/metamodel/notations/notation-<name>.md` | `_system/metamodel/stereotypes/stereotype.functional-requirement.<name>.md` |
| `type-`, `rel-`, `fw-`, `proj-`, `rule-` prefixes | `type.`, `relation.`, `framework.`, `projection.`, `rule.` |
| `notation:` on FR pages | `stereotype:` |
| `default_notation` in `wiki.yaml` | `default_stereotypes:` with one entry per type, e.g. `functional-requirement: agile` |
| `custom/notations/` | `custom/stereotypes/` |

The product's own default is `stereotype-default:` on the type page (`agile`
for FR). A project overrides it per type in `default_stereotypes:`.

These renames touch the dashboard (it reads the prefixes and `notation:`), the
lint and its tests, the workflows and skills, and need one sync migration for
existing projects.

## Open points

- The FR `stereotype:` field lists the product's stereotypes as allowed values.
  A project's own stereotypes have to be allowed too.
- The goal's Impact section follows the stereotype's own section. A type body
  can only be inserted in one place; if a type ever needs shared parts at the
  top and at the bottom, `super` is not enough.
- Domain term `value-object` and `sum-type`, and the FR stereotypes `agile`,
  `ears` and `prose`, are left out of this example; they follow the same
  pattern.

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
