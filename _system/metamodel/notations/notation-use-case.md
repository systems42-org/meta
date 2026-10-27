---
type: metamodel
construct: notation
name: use-case
aliases: [Cockburn, "Use case"]
title: Cockburn use case
default: false
levels: [kite, sea, fish]
implementable_levels: [sea, fish]
fields:
  - {name: primary-actor, kind: link, relation: primary-actor, required: true, doc: "stakeholder whose goal the use case is"}
anchors: [MoSCoW]
body:
  - {heading: Primary actor, levels: [kite, sea, fish], purpose: "the actor whose goal is served"}
  - {heading: Goal, levels: [kite, sea, fish], purpose: "single sentence from the primary actor's perspective"}
  - {heading: Stakeholders & interests, levels: [kite, sea, fish], purpose: "stakeholder needs affected by the outcome"}
  - {heading: Preconditions, levels: [sea, fish], purpose: "conditions that hold before the flow"}
  - {heading: Trigger, levels: [sea, fish], purpose: "event that starts the flow"}
  - {heading: Main flow, levels: [sea, fish], purpose: "actor actions and system responses"}
  - {heading: Alternate / exception flows, levels: [sea, fish], purpose: "branches and failure paths"}
  - {heading: Postconditions, levels: [sea, fish], purpose: "success and minimal guarantees"}
  - {heading: Special requirements, levels: [sea, fish], purpose: "links to quality requirements and constraints"}
---

# Notation: Cockburn use case

Use-case requirements are functional requirements, stored in
`wiki/functional-requirements/` with `notation: use-case`. Levels are Cockburn's
`kite`, `sea` and `fish`. New pages receive `FR-NNN` IDs. When migrating an
existing use case, preserve its ID.
