---
type: metamodel
construct: projection
name: deployment-diagram
aliases: [proj-deployment-diagram]
reads:
  - {type: deployment-node, fields: [parent, environment, hosts, connects]}
  - {type: building-block, fields: []}
  - {type: external-interface, fields: []}
output: diagram
stored: false
implemented: none
anchor: arc42
---

# Projection: deployment diagram

arc42 section 7: nodes nested by [[rel-parent]], the building blocks they
[[rel-hosts|host]] inside them, [[rel-connects]] channels as lines; one diagram per
`environment`. Never stored.
