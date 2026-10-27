---
type: metamodel
construct: relation
name: superseded-by
aliases: [rel-superseded-by]
field: superseded-by
direction: directed
semantics: revision
inverse: supersedes
inverse_stored: false
reciprocity: none
edges:
  - {from: decision-record, to: decision-record, cardinality: "0..1", note: "set on the old record together with status: deprecated"}
---

# Relation: superseded by

Points from a replaced decision to its successor. Unlike [[rel-amends]] it is
stored on the *old* record, which is deprecated at the same time.
