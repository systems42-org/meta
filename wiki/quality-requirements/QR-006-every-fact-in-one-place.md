---
id: QR-006
type: quality-requirement
title: Every fact in one place
status: draft
created: 2026-12-01
updated: 2026-12-01
sources: ["[[SRC-042-requirements-for-types-and-templates]]"]
related: ["[[DT-027-metamodel]]", "[[FR-041-check-the-metamodel-for-consistency]]", "[[QR-007-understandable-for-maintainers]]"]
tags: [quality-requirement]
attribute: maintainability
priority: must
testable: true
---

# Every fact in one place

**Quality attribute.** Maintainability (ISO 25010: modifiability). Each fact about the method is stated once.

**Scenario (ATAM style).**
- **Source.** A [[STK-008-founders-and-maintainers|maintainer]].
- **Stimulus.** They add a field to a type.
- **Environment.** Normal evolution of the [[DT-027-metamodel|metamodel]].
- **Response.** They change only the type's own files, and the automatic consistency check ([[FR-041-check-the-metamodel-for-consistency|FR-041]]) names every file they forgot.
- **Measure.** Each fact is stated once. Every forgotten file is named.

**Applies to.** [[FR-041-check-the-metamodel-for-consistency|FR-041]].
**Tensions.** None known.
