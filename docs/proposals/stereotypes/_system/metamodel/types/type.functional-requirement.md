---
type: metamodel
construct: type
name: functional-requirement
aliases: [type-functional-requirement, FR]
prefix: FR
folder: wiki/functional-requirements
template: _system/templates/en/template.functional-requirement.md
label: Functional requirement
label_de: Funktionale Anforderung
block: R2
lifecycle: content
stereotype-required: true
stereotype-default: agile
stereotypes-open: true
stereotypes: [agile, use-case, ears, prose]
naming: "Defined by the stereotype"
fields:
  - {name: stereotype, kind: enum, values: [agile, use-case, ears, prose], required: true, doc: "the product stereotypes; on an open type a stereotype under custom/stereotypes/ is valid too. An explicit choice, else default_stereotypes.functional-requirement in wiki.yaml, else stereotype-default"}
  - {name: level, kind: scalar, required: true, doc: "one of the stereotype's levels; independent of graph depth"}
  - {name: parent, kind: link-list, relation: parent, doc: "coarser item(s); several allowed, so the hierarchy is a graph"}
  - {name: building-blocks, kind: link-list, relation: concerns, doc: "building blocks this requirement concerns (FR-005)"}
  - {name: priority, kind: enum, values: [Must, Should, Could, "Won't"], doc: "MoSCoW"}
  - {name: release, kind: scalar, doc: "release/milestone tag; `unscheduled` = not planned"}
  - {name: lane, kind: enum, values: [backbone, platform, display], doc: "story-map lane"}
  - {name: order, kind: int, doc: "narrative order within the lane"}
  - {name: goal, kind: link-list, relation: goal, doc: "goals served; [] = explicit enabler"}
  - {name: delivery, kind: enum, values: [partial, implemented, outdated, removed], doc: "optional, on implementable levels only"}
  - {name: delivery-checked, kind: timestamp, doc: "optional ISO 8601 check timestamp"}
anchors: [MoSCoW, req42]
projections: [story-map, backlog-ranking, goal-coverage]
---

# Type: functional requirement

req42 block 04. Every functional requirement has a stereotype:
[[stereotype.functional-requirement.use-case|use-case]], agile, ears or prose. The stereotype brings the levels, the extra fields and
the whole body. This type has no body of its own.

`stereotypes-open: true`: a project may add its own stereotypes for this type
under `custom/stereotypes/`. They stay the project's and sync never touches
them. Their names are valid values of `stereotype:` next to the product's.
A project stereotype may keep its template embedded in its one file, written
in the project's language.

(The rest of today's explanation of the hierarchy, delivery fields and
`goal: []` stays here unchanged and is left out of this example.)
