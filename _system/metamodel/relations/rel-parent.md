---
type: metamodel
construct: relation
name: parent
aliases: [rel-parent]
field: parent
direction: directed
semantics: hierarchy
inverse: children
inverse_stored: false
reciprocity: none
edges:
  - {from: functional-requirement, to: functional-requirement, cardinality: "0..*", note: "story → feature → epic; several parents make it a graph, the dashboard draws the first (DR-012)"}
  - {from: goal, to: goal, cardinality: "0..1", note: "objective → vision (DR-016)"}
  - {from: data-model, to: data-model, cardinality: "0..1", note: "sum-type variant → sum-type (DR-019)"}
---

# Relation: parent

The hierarchy edge, reused by three types with the same meaning: *coarser item*.
"Children" is never stored; the [[proj-goal-tree]], the FR breakdown and the
[[proj-story-map]] project it.
