---
type: metamodel
construct: stereotype
name: use-case
aliases: [Cockburn, "Use case"]
title: Cockburn use case
extends: functional-requirement
template: _system/templates/en/template.functional-requirement.use-case.md
levels: [kite, sea, fish]
implementable_levels: [sea, fish]
delivery_states: [partial, implemented, outdated, removed]
fields:
  - {name: primary-actor, kind: link, relation: primary-actor, required: true, doc: "stakeholder whose goal the use case is"}
  - {name: scope-building-block, kind: link, relation: scope-building-block, required: true, doc: "exactly one building block, or the context for a whole-system use case (FR-005)"}
rules: []
anchors: []
---

# Stereotype: use case

Multi-step interactions with successful alternatives and failure paths,
written as Cockburn-style use cases on the goal levels kite, sea and fish.
Its template replaces the whole body; it does not use `<!-- super -->`.

## Writing a use case

- Keep only the template blocks whose `levels:` marker names the page's level,
  and drop the markers.
- Title: the primary actor's goal as verb + object. New pages get `FR-NNN`
  IDs; migrated use cases keep their `UC-NNN` IDs.
- At Kite level, include an extension only if it changes the Kite's outcome,
  the next user goal or a handoff between goals. Number each extension after
  its main-flow step.
- At sea and fish level, Agile features and stories may also refine this use
  case. The dashboard lists them under "Realized by".

(Today's section "Derive use cases during Capture" moves here unchanged and is
left out of this example.)
