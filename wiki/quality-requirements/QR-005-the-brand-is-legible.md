---
id: QR-005
type: quality-requirement
title: The brand is legible
status: draft
created: 2026-11-26
updated: 2026-11-26
sources: ["[[SRC-040-systems42-logo]]"]
related: ["[[CON-006-the-systems42-logo]]", "[[DR-024-graphical-brand-requirements]]"]
tags: [quality-requirement, brand]
attribute: usability
priority: must
testable: true
---

# The brand is legible

**Quality attribute.** Usability (ISO 25010: user interface aesthetics,
accessibility) — the logo, the wordmark and every text in the brand colours can
be read, on light and dark backgrounds.

**Scenario (ATAM style).**
- **Source.** A maintainer changes a colour of the logo or of a palette derived
  from it ([[CON-006-the-systems42-logo|CON-006]], rule 6).
- **Stimulus.** The change is about to be released on the website or in the
  dashboard.
- **Environment.** Light and dark theme; light and dark browser tab bars.
- **Response.** The contrast is measured and the change is released only if
  every threshold below holds.
- **Measure.** By WCAG 2.2:
  - every text, including the wordmark and accents, reaches **4.5:1**, large
    text **3:1** (WCAG 1.4.3);
  - each strand of the logo reaches **3:1** against its background (WCAG 1.4.11);
  - each strand of the favicon (light version) reaches **3:1** against a white
    and a dark tab bar.

  Measured on 2026-11-26 ([[SRC-040-systems42-logo|SRC-040]] and the website
  palette, [systems42.org-site#13](https://github.com/systems42-org/systems42.org-site/pull/13)):
  website text at least 4.56:1 (light) and 4.94:1 (dark); the dark logo on
  `#0e1726` green 5.2:1, blue 4.9:1; the light favicon on a dark tab bar 3.6:1
  and 3.2:1, close to the limit. (Human-confirmed 2026-11-26.)

**Applies to.** [[CON-006-the-systems42-logo|CON-006]].
**Tensions.** The favicon's blue on dark tab bars sits at 3.2:1, so a darker
logo blue would fail it; "recognisable at 16 px" is not measured and stays a
statement in [[CON-006-the-systems42-logo|CON-006]].
