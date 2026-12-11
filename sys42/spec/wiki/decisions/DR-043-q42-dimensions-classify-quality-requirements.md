---
id: DR-043
type: decision-record
title: Q42 dimensions classify quality requirements, not the ISO 25010 attribute
status: accepted
created: 2026-12-02
updated: 2026-12-03
sources: []
related: ["[[QR-001-model-independence]]", "[[QR-002-harness-independence]]", "[[QR-003-sub-index-navigability]]", "[[QR-005-the-brand-is-legible]]", "[[QR-006-every-fact-in-one-place]]", "[[QR-007-understandable-for-maintainers]]", "[[QR-008-safe-evolution-of-derived-projects]]", "[[QR-009-translatable]]", "[[QR-010-small-agent-context]]"]
tags: [decision-record]
aliases: []
kind: architecture
decided: 2026-12-02
decision-makers: [Gernot Starke]
consulted: []
informed: []
drivers: []
amends: ["[[DR-002-content-type-taxonomy]]"]
superseded-by: []
---

# Q42 dimensions classify quality requirements, not the ISO 25010 attribute

> follows [[MADR]]

## Context and Problem Statement

A quality requirement carried one ISO 25010 characteristic in `attribute:`
(performance, reliability, security, usability, maintainability, portability,
compatibility, functional suitability) and an "ATAM-style" scenario. Real
requirements touch more than one quality: finding the requirements of a
building block quickly is maintainable and usable at once. ISO 25010 forces
one place in a strict hierarchy. The human asked for quality requirements
along the Q42 approach of arc42, with more than one tag
([meta#35](https://github.com/systems42-org/systems42/issues/35)). The
systems42-dashboard wiki had already used Q42 `dimensions:` locally, and the
next method sync would have turned it back.

## Considered Options

1. Keep the ISO 25010 `attribute:`, one value per requirement.
2. ISO 25010 characteristics, but as a list with several values.
3. Q42: `dimensions:`, one or more of the nine Q42 dimensions (reliable,
   flexible, maintainable, efficient, usable, safe, secure, suitable,
   operable), with the scenario as a Q42 quality scenario.

## Decision Outcome

Chosen option: **3, Q42 dimensions**, because the dimensions overlap by
design, so a requirement can carry every quality it touches, and
[quality.arc42.org](https://quality.arc42.org) gives for each characteristic,
including every ISO 25010 one, the dimensions it belongs to, plus example
requirements to borrow a measure from. The human: "it's way better than the
ISO stuff".

### Consequences

- Good: one requirement names every quality it touches, and the anchor
  [[Q42]] holds the checklist for the scenario.
- Good: the systems42-dashboard wiki and meta classify alike, so a sync keeps
  the dashboard wiki's `dimensions:`.
- Bad: every quality requirement had to be migrated. meta's nine pages are,
  and `new-project.sh sync` refuses a derived project whose pages still use
  `attribute:`, naming the change to make.
- Bad: a reader who knows only ISO 25010 has to look up the Q42 dimension.
  The anchor names where.

### Confirmation

`metamodel-lint.py` fails on a quality requirement without `dimensions:`, with
a value outside the nine, or with the old `attribute:`.

## Pros and Cons of the Options

- **1, ISO 25010 single attribute.** Known standard, no migration. Forces one
  quality per requirement where several apply.
- **2, ISO 25010 as a list.** Several values possible. Keeps the strict
  hierarchy and its eight top-level names, which say less about a requirement
  than the Q42 dimensions.
- **3, Q42.** Several overlapping dimensions, mapped to ISO 25010 on
  quality.arc42.org. Needs a migration of existing pages.

## More Information

The migration of meta's pages took each page's ISO sub-characteristic and its
Q42 dimensions from quality.arc42.org, then kept those the page's own text
supports. Amends [[DR-002-content-type-taxonomy|DR-002]], which drew the
quality requirement type on ISO 25010 and ATAM.
