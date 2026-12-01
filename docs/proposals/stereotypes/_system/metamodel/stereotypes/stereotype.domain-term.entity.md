---
type: metamodel
construct: stereotype
name: entity
extends: domain-term
template: _system/templates/en/template.domain-term.entity.md
fields:
  - {name: source-of-truth, kind: scalar, doc: "the system that owns the entity's data"}
  - {name: attributes, kind: structured-list, doc: "{name, type, multiplicity, identifier}"}
  - {name: relationships, kind: structured-list, relation: relationships, doc: "{to, label, kind, multiplicity}"}
rules:
  - "at least one attribute is an identifier"
anchors: []
---

# Stereotype: entity

A domain term with an identity of its own: two entities with the same
attributes are still two things. It keeps the plain term's sections and adds
its structure after them.

## Writing an entity

- **Identity** says what identifies the entity.
- `attributes:` lists `{name, type, multiplicity, identifier}`.
- `relationships:` lists `{to, label, kind, multiplicity}`. `kind` is one of
  association, aggregation, composition, generalization. The multiplicity
  applies at the target end and is omitted for generalization. A term can
  refer to itself, except through generalization.
- **Invariants / rules** are business rules that always hold.

value-object and sum-type are built the same way and are left out of this
example.
