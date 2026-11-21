---
type: metamodel
construct: type
name: crosscutting-concept
aliases: [type-crosscutting-concept, CC]
prefix: CC
folder: wiki/crosscutting-concepts
template: _templates/crosscutting-concept.md
label: Crosscutting concept
label_de: Querschnittliches Konzept
block: A5
lifecycle: content
stereotypes: []
naming: "the topic, e.g. Logging, Error handling"
fields:
  - {name: applies-to, kind: link-list, relation: applies-to, doc: "the building blocks it concerns; empty = all"}
  - {name: drivers, kind: link-list, relation: drivers, doc: "the quality requirements and constraints it serves"}
  - {name: decisions, kind: link-list, relation: shaped-by, doc: "the decision records that chose it"}
anchors: [arc42]
projections: []
---

# Type: crosscutting concept

arc42 section 8: a practice, pattern, rule or solution idea applied
consistently across several building blocks — the basis of conceptual
integrity. Always called *crosscutting concept*, never *concept*: a glossary
concept is a [[type-domain-term]]. A choice among alternatives is a
[[type-decision-record]], a limit is a [[type-constraint]]; this page holds the
practice and links them. Pick only the topics the system needs.
