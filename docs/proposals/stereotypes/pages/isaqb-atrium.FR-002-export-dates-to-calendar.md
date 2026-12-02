---
id: FR-002
type: functional-requirement
title: "Termine in den Kalender übernehmen"
status: draft
created: 2026-10-19
updated: 2026-10-20
sources: ["[[SRC-022-fr-training-finder]]"]
related: ["[[UC-003-find-accredited-training]]", "[[GLO-029-training-finder]]", "[[GLO-028-training-date]]", "[[GLO-024-elearning]]", "[[STK-004-certification-prospect]]", "[[FR-001-share-search-as-link]]", "[[GLO-033-module-page]]"]
tags: [functional-requirement, training-finder]
stereotype: agile
level: story
parent: ["[[UC-003-find-accredited-training]]"]
priority: Could
release: unscheduled
lane: display
order: 2
goal: ["[[GOAL-003-fast-training-date-search]]"]
aliases: ["Export dates to calendar", "US-07-09"]
---

# Termine in den Kalender übernehmen

> **EN:** A single date as an ICS file, or all upcoming dates of a module as a subscribable ICS feed.

## Story

**Als** [[STK-004-certification-prospect|Zertifizierungsinteressierte]] **möchte ich** einen Termin oder alle Termine eines Moduls in meinen Kalender übernehmen, **damit** ich sie mit meinem Terminplan abgleichen kann, ohne atrium offen zu halten.
> follows [[user-story-format]], [[INVEST]]

**Acceptance criteria.**  <!-- follows [[acceptance-criteria]] -->

- **Gegeben** ich betrachte einen [[GLO-028-training-date|Termin]], **wenn** ich „In Kalender übernehmen“ wähle, **dann** erhalte ich eine ICS-Datei mit Titel (Modul und Anbieter), Start und Ende mit Zeitzone, Ort oder „Online“ und dem Buchungslink in der Beschreibung.
- **Gegeben** ich betrachte die Modulseite oder habe im Finder ein Modul gefiltert, **wenn** ich den Kalender-Feed wähle, **dann** erhalte ich die ICS-Adresse für alle anstehenden Termine dieses Moduls, abonnierbar.
- **Gegeben** ein [[GLO-024-elearning|eLearning]]-Termin hat nur ein Verfügbarkeitsfenster, **wenn** ich ihn übernehme, **dann** erscheint er als ganztägiger Zeitraum mit dem Hinweis „jederzeit innerhalb des Fensters“.
- **Gegeben** ich öffne die ICS-Datei in einem gängigen Kalender (Apple, Google, Outlook), **wenn** sie importiert wird, **dann** erscheinen Titel, Zeit und Ort korrekt, insbesondere die Zeitzone.

Laut Quelle ist ein ICS-Feed je Modul ohnehin Teil der Feeds (atrium-reqs, Kapitel 02, noch nicht erfasst); die Story macht ihn im Finder erreichbar.

## Hierarchy

- **Parent:** [[UC-003-find-accredited-training]], Alternativablauf A4 (Sonderfall des Use Case, Entscheidung 2026-10-19).
- **Children:** keine.

> [!note] Open points
> Keine. `parent:` auf einen Use Case ist seit der Ergänzung von [[DR-011-use-cases-are-functional-requirements|DR-011]] erlaubt.
