---
id: QR-007
type: quality-requirement
title: Understandable for maintainers
status: draft
created: 2026-12-01
updated: 2026-12-01
sources: ["[[SRC-042-requirements-for-types-and-templates]]"]
related: ["[[DT-027-metamodel]]", "[[FR-040-evolve-the-method]]", "[[QR-006-every-fact-in-one-place]]", "[[QR-003-sub-index-navigability]]"]
tags: [quality-requirement]
attribute: maintainability
priority: must
testable: true
---

# Understandable for maintainers

**Quality attribute.** Maintainability (ISO 25010: analysability). The [[DT-027-metamodel|metamodel]] is easy to understand.

**Scenario (ATAM style).**
- **Source.** Someone new to the method, for example a new [[STK-008-founders-and-maintainers|maintainer]].
- **Stimulus.** They ask what a type is, what its page looks like and which rules apply.
- **Environment.** The metamodel as shipped.
- **Response.** They find each answer at a predictable place.
- **Measure.** At most 2 reads per type.

**Applies to.** [[FR-040-evolve-the-method|FR-040]].
**Tensions.** None known.
