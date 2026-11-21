---
id: DN-NNN
type: deployment-node
title: <the node's name>
status: draft         # draft | review | accepted | deprecated
created: {{date}}
updated: {{date}}
sources: []
related: []
tags: [deployment-node]
parent:               # [[DN-...]] the enclosing node; empty = level 1
environment:          # optional: production | test | dev | …
hosts: []             # [[BB-...]] deployed here
connects: []          # [[DN-...]] / [[EIF-...]] it has a channel to
---

# {{title}}

> follows [[arc42]] (section 7)

## Purpose

<What this node is and why it exists, in one or two sentences.>

## Quality / Performance

<Optional. Characteristics of this infrastructure element.>
