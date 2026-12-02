---
id: "FR-001"
type: "functional-requirement"
title: "Buch zur Lieferung bestellen"
status: "draft"
created: "2026-11-28"
updated: "2026-11-28"
sources: ["[[SRC-002-mvp-brief]]"]
related: []
tags: ["functional-requirement"]
stereotype: use-case
level: "kite"
parent: []
building-blocks: []
priority: "Must"
release: "mvp"
lane: "backbone"
order: null
goal: ["[[GOAL-001-buy-products-online]]", "[[GOAL-002-direct-website-orders]]"]
delivery: null
delivery-checked: null
primary-actor: "[[STK-001-shopper]]"
scope-building-block: "[[CTX-001-shop-example-pilot]]"
---

# Buch zur Lieferung bestellen

## Ziel

**Primärakteur.** [[STK-001-shopper|Kundin oder Kunde]].
**Unterstützende Akteure.** [[STK-002-bookseller|Buchhändler]], [[EIF-001-payperback|Payperback]].
**Geltungsbereich.** [[CTX-001-shop-example-pilot|Shop Example im Pilot]].
**Ziel.** Ich möchte ein bereits ausgewähltes Buch am Handy zur Lieferung bestellen und sofort eine Versandzusage erhalten.

## Begründung

Die Buchhandlung erprobt direkte Bestellungen bekannter Titel und prüft die Übergabe der Versandangaben.

## Beteiligte und Interessen

- [[STK-001-shopper|Kundin oder Kunde]] möchte selbstständig bestellen und die Bestätigung erkennen.
- [[STK-002-bookseller|Buchhändler]] braucht die bestätigte Bestellung mit den Versandangaben am Ladencomputer.

## Hauptablauf

1. Die Kundin [[FR-002-find-known-title|findet ihren Titel]] im freigegebenen Sortiment.
2. Die Kundin [[FR-003-checkout-as-guest|bestellt als Gast]]. Der Shop bestätigt die erfolgreiche Testzahlung mit einer Bestellbestätigung samt Versandzusage.
3. Der Buchhändler [[FR-004-view-confirmed-order|prüft die bestätigte Bestellung]] in seiner Bestellübersicht.

## Erweiterungen

- *1a.* Der Titel fehlt im freigegebenen Sortiment. Der Shop weist gemäß [[FR-002-find-known-title|Titelauswahl]] darauf hin ([[log#Abschlussrunde zum MVP-Briefing|Abschlussrunde]]). Der Ablauf für diesen Titel endet.

## Minimalgarantie

Bei abgelehnter Testzahlung bleibt der [[DT-002-cart|Warenkorb]] erhalten. Eine Bestellung entsteht mit der erfolgreichen Testzahlung ([[log#Grilling zum MVP-Briefing|Grilling]]).

## Erfolgsgarantie

Die Kundin erhält eine Bestellbestätigung mit Versandzusage. Für den Buchhändler steht die bestätigte [[DT-003-order|Bestellung]] mit den Versandangaben bereit.

## Hierarchie

- **Teilziele.** [[FR-002-find-known-title|Bekannten Buchtitel finden]], [[FR-003-checkout-as-guest|Als Gast zur Lieferung bestellen]], [[FR-004-view-confirmed-order|Bestätigte Bestellung für den Versand einsehen]].
