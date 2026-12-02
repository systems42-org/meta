---
type: metamodel
construct: type
name: goal
aliases: [type-goal, GOAL]
prefix: GOAL
folder: wiki/goals
template: _system/templates/en/template.goal.md
label: Goal
label_de: Ziel
block: R1
lifecycle: content
stereotype-required: true
stereotypes: [vision, objective]
naming: "noun phrase, outcome-oriented"
fields:
  - {name: stereotype, kind: enum, required: true, doc: "one of `stereotypes:`"}
  - {name: beneficiary, kind: link-list, relation: beneficiary, doc: "who gets the benefit (PAM Advantage)"}
  - {name: short_title, kind: scalar, doc: "label for diagram nodes; empty = title"}
anchors: [PAM, SMART, req42]
projections: [goal-tree, goal-coverage]
---

# Type: goal

req42 block 01. Every goal is a [[stereotype.goal.vision|vision]] or an
[[stereotype.goal.objective|objective]]. This page holds what both share: the
beneficiaries, a short title, and the Impact section at the end of the page.
The stereotype pages add their own fields, rules and body.

"Ziele sind Anforderungen": goals are the requirements that should stay stable
for their period. Goals are the goal space (why), not the solution space (how);
FR, QR and CON carry the latter.

## Writing a goal

- Title: a noun phrase with a clear outcome, e.g. "Real-time transparency for
  families".
- `beneficiary:` names the stakeholders who get the benefit. Further affected
  stakeholders go under `related:`.
- `short_title:` is optional. Use it when the goal tree or the goal/epic map
  is too tight for the full title.
- The Impact section's "Served by" is projected from the `goal:` field of FRs.
  Never maintain it by hand.
