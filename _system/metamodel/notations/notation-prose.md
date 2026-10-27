---
type: metamodel
construct: notation
name: prose
aliases: [Prose]
title: Prose with acceptance criteria
default: false
levels: [feature, requirement]
implementable_levels: [requirement]
fields: []
anchors: [acceptance-criteria]
body:
  - {heading: Rationale, levels: [feature, requirement], purpose: "why the requirement exists"}
  - {heading: Requirement, levels: [feature, requirement], purpose: "prose with context and exceptions"}
  - {heading: Acceptance criteria, levels: [requirement], purpose: "checklist or Given/When/Then outcomes with concrete examples"}
---

# Notation: Prose

Use for requirements with exceptions or context that do not fit a single
EARS sentence. Prefer EARS where it fits. Write measurable acceptance criteria
as a checklist or Given/When/Then examples.
