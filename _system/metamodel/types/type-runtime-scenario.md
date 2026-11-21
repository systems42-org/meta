---
type: metamodel
construct: type
name: runtime-scenario
aliases: [type-runtime-scenario, RS]
prefix: RS
folder: wiki/runtime-scenarios
template: _templates/runtime-scenario.md
label: Runtime scenario
label_de: Laufzeitszenario
block: A4
lifecycle: content
stereotypes: []
naming: "what happens, as a verb phrase"
fields:
  - {name: participants, kind: link-list, relation: participants, doc: "the building blocks and external interfaces that interact"}
  - {name: realizes, kind: link-list, relation: realizes, doc: "the functional requirement or activity model this scenario carries out"}
  - {name: trigger, kind: scalar, doc: "what starts the scenario"}
anchors: [arc42]
projections: []
---

# Type: runtime scenario

arc42 section 6: how building blocks interact at runtime for one
architecturally relevant scenario — an important use case, a critical external
interface, start-up or shutdown, an error case. A representative selection,
not completeness. The requirements view of the same flow is the
[[type-activity-model]] or the FR; this page links it in [[rel-realizes]]
instead of repeating it, and adds the blocks in [[rel-participants]].
