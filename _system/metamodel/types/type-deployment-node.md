---
type: metamodel
construct: type
name: deployment-node
aliases: [type-deployment-node, DN]
prefix: DN
folder: wiki/deployment-nodes
template: _templates/deployment-node.md
label: Deployment node
label_de: Infrastrukturelement
block: A3
lifecycle: content
stereotypes: []
naming: "the node's name"
fields:
  - {name: parent, kind: link, relation: parent, doc: "the enclosing node; empty = infrastructure level 1"}
  - {name: environment, kind: scalar, doc: "optional: the environment, e.g. production, test, dev"}
  - {name: hosts, kind: link-list, relation: hosts, doc: "the building blocks deployed on this node"}
  - {name: connects, kind: link-list, relation: connects, doc: "channels to other nodes or external interfaces"}
anchors: [arc42]
projections: [deployment-diagram]
---

# Type: deployment node

arc42 section 7: one element of the technical infrastructure — environment,
location, computer, container, channel endpoint. Levels via [[rel-parent]]
(infrastructure level 1, 2, …), the mapping of software to infrastructure via
[[rel-hosts]], channels via [[rel-connects]]. The deployment diagram is a
[[proj-deployment-diagram|projection]], never drawn by hand. Neighbour systems
stay [[type-external-interface]] pages.
