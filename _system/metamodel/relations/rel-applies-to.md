---
type: metamodel
construct: relation
name: applies-to
aliases: [rel-applies-to]
field: applies-to
direction: directed
semantics: association
inverse: concerned-by
inverse_stored: false
reciprocity: none
edges:
  - {from: crosscutting-concept, to: building-block, cardinality: "0..*"}
---

# Relation: applies to

The building blocks a crosscutting concept concerns. Empty means all.
