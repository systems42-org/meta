---
type: metamodel
construct: relation
name: scope-building-block
aliases: [rel-scope-building-block]
field: scope-building-block
direction: directed
semantics: scope
inverse: use-cases-scoped
inverse_stored: false
reciprocity: none
edges:
  - {from: functional-requirement, to: building-block, cardinality: "1", note: "for notation: use-case; the system under discussion"}
---

# Relation: scope building block

The one building block a Cockburn use-case requirement treats as its system
under discussion, at any building-block level. Further blocks that take part
in or realise the use case are [[rel-concerns|concerns]] links
([[FR-005-link-a-requirement-to-a-building-block|FR-005]]).
