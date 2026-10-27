---
type: metamodel
construct: notation
name: agile
aliases: [Agile]
title: Agile
default: true
levels: [epic, feature, story]
implementable_levels: [story]
fields: []
anchors: [user-story-format, acceptance-criteria, INVEST, MoSCoW, story-mapping]
body:
  - {heading: Requirement, levels: [epic, feature, story], purpose: "user-story formulation; epics and features also state problem, success metric and scope"}
  - {heading: Acceptance criteria, levels: [story], purpose: "observable Given/When/Then outcomes"}
---

# Notation: Agile

The default planning notation. Levels are ordered from coarse to fine and map
to the existing Epic → Feature → Story projection. The `parent:` graph may skip
levels. Stories use the user-story format, acceptance criteria and INVEST.
