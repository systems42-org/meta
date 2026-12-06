---
id: SRC-047
type: source
title: Record roadmap entries
status: ingested
created: 2026-12-06
updated: 2026-12-06
tags: [source]
source-type: document
origin: raw/ingested/record-roadmap-entries.md
captured: 2026-12-06
sha256: 07a89a9c3b42fdd7a4a3196530ea467218862bb73ef7fdcf44bb258309fdd9cf
ingested-pages: ["[[FR-048-record-roadmap-entries]]", "[[DR-046-roadmap-owns-release-assignments]]"]
---

# Record roadmap entries

Approved source for planning deliverables and their timing, responsibility, and resource dependencies in R5 (Roadmap).

## Closing round

1. Is R5 (Roadmap) a Must or a Should? → Must.

## Decisions while grilling

- R5 (Roadmap) owns release assignments. The story map derives each story's release from its assignment in the roadmap.
- Migrate named legacy `release` values once. Link the stories to matching release entries and create draft entries for missing releases, with unknown dates and responsibility left open. Empty values, `backlog`, and `unscheduled` stay unplanned.
- Preserve the precision of planned delivery timing as day, month, quarter, or year. Leave the date open if it is unknown.
- A roadmap entry may name one responsible person or team. Link the existing stakeholder or team resource when there is a page, or name the person or team in prose. Record resource dependencies separately through `uses`.
- Each story may belong to at most one planned release. Systems42 reports duplicate assignments. Other roadmap entries may refer to the same story.
