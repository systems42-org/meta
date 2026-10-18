---
id: QR-004
type: quality-requirement
title: Current browser support
status: draft
created: 2026-10-18
updated: 2026-10-18
sources: ["[[SRC-011-dashboard-firefox-shutdown]]"]
related: ["[[FR-010-requirements-dashboard]]", "[[DR-022-dashboard-self-shutdown-lifecycle]]", "[[STK-009-workshop-facilitator]]", "[[STK-007-subject-matter-experts]]"]
tags: [quality-requirement]
attribute: portability
priority: must
testable: true
---

# Current browser support

**Quality attribute.** Portability (ISO 25010: adaptability) — the
[[FR-010-requirements-dashboard|dashboard]] behaves the same in every current
desktop and mobile browser, not only in the one it was built with.

**Supported browsers.** The latest two stable major versions, at release time, of:
- **Desktop:** Firefox, Chrome, Edge, Safari (macOS).
- **Mobile:** Safari (iOS), Chrome (Android) — workshop participants join from
  their phones via the QR code / join page.

**Scenario (ATAM style).**
- **Source.** The [[STK-009-workshop-facilitator|workshop facilitator]] on a
  laptop, or a participant ([[STK-007-subject-matter-experts|subject matter
  expert]]) on a phone.
- **Stimulus.** Opens and uses the dashboard in any supported browser.
- **Environment.** A normal workshop; the dashboard runs on the facilitator's
  machine.
- **Response.**
  1. Every dashboard page renders and is usable: navigation, search, diagrams
     and graphs, theme switch; on a phone at phone width without horizontal
     scrolling.
  2. The dashboard keeps running while at least one of its pages is open —
     including Back/Forward, reload, and a tab left in the background for 5 minutes.
  3. Once the last page is closed, the dashboard stops itself (as decided in
     [[DR-022-dashboard-self-shutdown-lifecycle|DR-022]]).
- **Measure.** All three hold in every supported browser; the stop in (3)
  happens within **30 s** of the last page closing.

**Verification.** For now a manual check before each release, on desktop and on
a real iPhone and Android phone (human, 2026-10-18). Automated cross-browser
tests are a later option, not part of this requirement.

> [!note] Why this exists
> In Firefox the dashboard stopped itself while a page was still open: Back/Forward
> restored the previous page without it reporting itself as open again. It was
> only noticed by chance, because day-to-day use was in Chrome.

**Applies to.** [[FR-010-requirements-dashboard|FR-010]] and its stories.
**Tensions.** Newer browser features vs. the oldest supported Safari version.
