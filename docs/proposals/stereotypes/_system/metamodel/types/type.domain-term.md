---
type: metamodel
construct: type
name: domain-term
aliases: [type-domain-term, DT]
prefix: DT
folder: wiki/domain-terms
label: Domain term
label_de: Domänenbegriff
block: C5
lifecycle: content
naming: One canonical term per meaning and bounded context.
fields:
  - {name: bounded-context, kind: scalar}
  - {name: agreed, kind: bool}
  - {name: stereotype, kind: enum, values: [entity, value-object, sum-type], required: false, doc: "empty for a plain term; entity has a page, value-object and sum-type are left out of this example"}
  - {name: parent, kind: link-list, relation: parent, stereotypes: [entity, value-object, sum-type], doc: "a sum-type variant links to its sum type"}
  - {name: attributes, kind: structured-list, stereotypes: [entity, value-object, sum-type], doc: "{name, type, multiplicity, identifier}"}
  - {name: relationships, kind: structured-list, relation: relationships, stereotypes: [entity, value-object, sum-type], doc: "{to, label, kind, multiplicity}"}
anchors: [req42]
projections: [terminology-graph, entity-diagram]
---

# Type: domain term

A definition records a meaning in the domain. A plain term has no stereotype
and uses this type's template alone. A term with a stereotype
([[stereotype.domain-term.entity|entity]], value-object, sum-type) also
carries structure: attributes and typed relationships. [[relation.related]]
applies to all terms. See DR-039.

## Writing a domain term

- **Definition** is one canonical sentence.
- **In context** says where this meaning applies.
- **Distinguish from** names related terms and how they differ.
