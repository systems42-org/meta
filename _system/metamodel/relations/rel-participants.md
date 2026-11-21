---
type: metamodel
construct: relation
name: participants
aliases: [rel-participants]
field: participants
direction: directed
semantics: actor
inverse: participates-in
inverse_stored: false
reciprocity: none
edges:
  - {from: runtime-scenario, to: building-block, cardinality: "0..*"}
  - {from: runtime-scenario, to: external-interface, cardinality: "0..*"}
---

# Relation: participants

The building blocks and neighbour systems that interact in a runtime scenario.
