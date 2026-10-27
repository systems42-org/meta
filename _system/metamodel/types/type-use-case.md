---
type: metamodel
construct: type
name: use-case
aliases: [type-use-case, UC]
prefix: UC
folder: wiki/use-cases
template: _templates/use-case.md
label: Use case
label_de: Anwendungsfall
block: R4
lifecycle: content
stereotypes: []
naming: "verb + object, the actor's goal (convention A)"
fields:
  - {name: primary-actor, kind: link, relation: primary-actor}
  - {name: level, kind: enum, values: [summary, user-goal, subfunction], doc: "Cockburn altitude of the goal"}
  - {name: priority, kind: enum, values: [must, should, could, wont], doc: "MoSCoW"}
anchors: [MoSCoW, req42]
projections: []
---

# Type: use case

req42 block 05: an actor's goal with preconditions, main flow, alternates and
postconditions. Use cases and functional requirements are **parallel structures**:
a use case may exist without an epic, an epic may have only features and stories,
and both vocabularies may be used side by side. How their granularities compare is
**deliberately undecided** — see [[altitude]]. Supporting actors and the steps'
links to FRs are prose wikilinks, not declared relations.
