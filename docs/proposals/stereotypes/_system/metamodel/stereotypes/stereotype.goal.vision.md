---
type: metamodel
construct: stereotype
name: vision
extends: goal
template: _system/templates/en/template.goal.vision.md
fields:
  - {name: tile_claim, kind: scalar, doc: "one short line for the dashboard's Vision tile"}
rules:
  - "exactly one vision per wiki"
anchors: []
---

# Stereotype: vision

The overarching narrative of the system: the one roof all objectives hang
under. Exactly one per wiki. Objectives point to it with `parent:`; the vision
itself has no parent.

## Writing a vision

- Follow the Geoffrey Moore format: for a target group with a need, the system
  is a category that brings a key benefit.
- The contrast clause ("Unlike …") is optional. Include it only when market
  positioning against concrete alternatives is part of the vision. For a
  positive, inviting vision, omit it.
- `tile_claim:` is one short line (about 90 characters or fewer) for the
  dashboard's Vision tile and the req42 section-01 sub-headline. It is the
  pitch, not the whole Moore paragraph. Empty means no claim is shown.
