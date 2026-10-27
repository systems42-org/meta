---
id: FR-NNN
type: functional-requirement
title: <Name>
status: draft
created: {{date}}
updated: {{date}}
sources: []
related: []
tags: [functional-requirement]
notation: agile       # selected notation; defaults to `agile`
level: story          # one of the notation's ordered levels
parent: []            # [[FR-...]]; graph edge independent of notation level
priority: Should      # Must | Should | Could | Won't ([[MoSCoW]])
release: unscheduled
lane: backbone
order:
goal: []
delivery:             # optional; partial | implemented | outdated | removed
delivery-checked:     # optional ISO 8601 timestamp with timezone
---

# {{title}}

<!-- Optional delivery fields on directly implementable levels:
     `delivery: partial | implemented | outdated | removed` and
     `delivery-checked: <ISO 8601 timestamp>`. Blank or absent means no record.
     `notation` selects the writing form and `level` selects one of its ordered
     levels. Read `_system/metamodel/notations/<notation>.md` for the body
     sections, extra fields and anchors. A project-specific notation can live in
     `_system/notations/`. `parent:` is a graph and may skip notation levels. -->

## Requirement

<!-- Agile default: a user-story sentence plus acceptance criteria; epic/feature
     levels also carry problem, success metric and scope. Other notations use
     the body form specified by their notation page. -->

As a [[STK-...]] **&lt;role&gt;** I want **&lt;goal&gt;**, so that **&lt;benefit&gt;**.

**Acceptance criteria.** — when required by the Agile level (> follows [[acceptance-criteria]])

- **Given** &lt;context&gt; **when** &lt;action&gt; **then** &lt;observable outcome&gt;.

**PROBLEM / GOAL** — for Agile epic/feature levels

<the user + business problem this addresses>

**Success metric(s).**

<how we'll know it worked — frame via [[PAM]] / [[SMART]]>

**Scope.** in: <…> · out: <…>

## Hierarchy

- **Parent:** see `parent:`.
- **Children:** <finer items, or rely on `parent:` backlinks>

> [!note] Open points
> <ambiguities, missing children, untestable criteria → raise as [[ISS-...]]>

## History

<!-- Optional, always LAST: provenance / reframing notes as blockquotes. -->
