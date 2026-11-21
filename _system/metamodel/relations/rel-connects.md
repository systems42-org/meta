---
type: metamodel
construct: relation
name: connects
aliases: [rel-connects]
field: connects
direction: directed
semantics: association
inverse: connected-from
inverse_stored: false
reciprocity: none
edges:
  - {from: deployment-node, to: deployment-node, cardinality: "0..*"}
  - {from: deployment-node, to: external-interface, cardinality: "0..*"}
---

# Relation: connects

A channel between nodes, stored once on one side. The edges of the
[[proj-deployment-diagram]].
