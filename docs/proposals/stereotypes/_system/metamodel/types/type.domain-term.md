---
type: metamodel
construct: type
name: domain-term
aliases: [type-domain-term, DT]
prefix: DT
folder: wiki/domain-terms
template: _system/templates/en/template.domain-term.md
label: Domain term
label_de: Domänenbegriff
block: C5
lifecycle: content
stereotype-required: false
stereotypes: [entity, value-object, sum-type]
naming: One canonical term per meaning and bounded context.
fields:
  - {name: bounded-context, kind: scalar}
  - {name: agreed, kind: bool}
  - {name: stereotype, kind: enum, required: false, doc: "one of `stereotypes:`; empty for a plain term"}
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
