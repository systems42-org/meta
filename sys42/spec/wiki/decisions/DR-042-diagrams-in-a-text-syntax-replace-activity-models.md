---
id: DR-042
type: decision-record
title: Diagrams in a text syntax replace activity models
status: accepted
created: 2026-12-02
updated: 2026-12-03
sources: []
related: ["[[ACT-001-capture]]", "[[ACT-002-inspect]]", "[[ACT-003-resolve]]", "[[ACT-004-implement]]", "[[ACT-005-recover]]", "[[DR-038-functional-requirement-notations-and-levels]]", "[[DR-018-projections-from-typed-edges]]", "[[ISS-019-use-cases-folder-redundant]]"]
tags: [decision-record]
aliases: []
kind: architecture
decided: 2026-12-02
decision-makers: [Gernot Starke]
consulted: []
informed: []
drivers: []
amends: ["[[DR-002-content-type-taxonomy]]", "[[DR-040-arc42-sections-4-6-7-8-as-content-types]]"]
superseded-by: []
---

# Diagrams in a text syntax replace activity models

> follows [[MADR]]

## Context and Problem Statement

The team meeting in Munich on 2026-11-30 decided to test a content type that
holds diagrams in a text syntax, in place of the activity model
([meta#102](https://github.com/systems42-org/systems42/issues/102)). Activity
models were prose: a trigger, numbered steps, an outcome and exceptions. None
of the five ACT pages had a diagram.

The wiki needs diagrams that agents can update when the pages they show
change. A binary image cannot be updated by an agent, and a new diagram
language would reinvent what PlantUML and Mermaid already do. The grilling
session on 2026-12-02 settled the details
([decisions on meta#102](https://github.com/systems42-org/systems42/issues/102#issuecomment-7340379576)).

## Considered Options

1. One type `diagram`, one `.md` page per diagram with exactly one fenced
   block in PlantUML or Mermaid.
2. The same type, with the diagram source in a second file next to the page
   (`.puml`, `.mmd`), as the meeting first proposed.
3. A type named `model` instead of `diagram`.
4. More syntaxes from the start: Structurizr, yuhwa.
5. Keep the activity model and add diagrams to it.

## Decision Outcome

Chosen option: **1**, because one page per unit is how every other type
works, an agent edits one file, and Obsidian and GitHub render Mermaid in a
page body without help. Two files (option 2) would need a sidecar loader in
the dashboard and keep two files in step. "Model" (option 3) is taken twice
already, by R3 "Supporting Models" and by the metamodel.

- **Type:** `diagram`, prefix `DIA`, folder `wiki/diagrams/`, block R3. It
  serves every section, not only R3.
- **Fields:** `diagram-type` (activity, state, sequence, class, component,
  flowchart, mindmap, other) and `syntax` (plantuml, mermaid), both closed
  lists. A new value is a changelog entry.
- **Relation:** `shows:` names the pages a diagram shows, of any type. It
  replaces `actors:`. The `realizes` edge from a runtime scenario to an
  activity model is gone. A runtime scenario realizes the FR.
- **Keeping diagrams current:** whoever changes a page updates the diagrams
  that show it in the same commit (capture, resolve, implement). Inspect
  reports diagrams older than a page they show.
- **No duplicate of a projection:** a diagram never draws what a projection
  shows (context, entity diagram, white box, sequence, deployment, goal tree).
- **Checks:** `metamodel-lint.py` checks the structure. The dashboard's
  Docker image checks the syntax and renders PlantUML on the server
  ([systems42-dashboard#250](https://github.com/systems42-org/systems42-dashboard/issues/250)).
- **Migration:** ACT-001 to ACT-005 keep their IDs and file names and move to
  `wiki/diagrams/`. `ACT` stays an old prefix of the type, as `UC` did for
  functional requirements ([[DR-038-functional-requirement-notations-and-levels|DR-038]]).
  Their steps and exceptions became one PlantUML activity diagram each.

Structurizr (option 4) is out: its C4 views show what the A2, A3 and C1
projections already show. yuhwa stays a candidate. It has no activity, state
or class diagrams yet, and the project is young. Option 5 would keep a prose
type whose steps drift from any diagram added to it.

This amends [[DR-002-content-type-taxonomy|DR-002]] (the activity model is no
longer a type) and [[DR-040-arc42-sections-4-6-7-8-as-content-types|DR-040]]
(`realizes:` names only the FR). It answers the stored-versus-projected part of
[[ISS-019-use-cases-folder-redundant|ISS-019]] for diagrams that are drawn.
Diagrams derived from requirement flows would still be projections.

### Consequences

- Good: agents can read, diff and update every diagram, and `git` reviews it
  like any text.
- Good: `shows:` tells an agent which diagrams a change touches.
- Bad: PlantUML renders only where Java runs. The Go version and the Mac app
  of the dashboard show the source until a browser renderer exists.
- Bad: a dashboard release that knows `diagram` must ship before this
  metamodel reaches a wiki, otherwise R3 loses its view.
- Bad: a project with activity-model pages must migrate them by hand before
  `sync`. `sync` refuses until it has.
