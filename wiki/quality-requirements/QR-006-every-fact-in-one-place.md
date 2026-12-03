---
id: QR-006
type: quality-requirement
title: Every fact in one place
status: draft
created: 2026-12-01
updated: 2026-12-03
sources: ["[[SRC-042-requirements-for-types-and-templates]]"]
related: ["[[DT-027-metamodel]]", "[[FR-041-check-the-metamodel-for-consistency]]", "[[QR-007-understandable-for-maintainers]]", "[[QR-010-small-agent-context]]", "[[DR-044-types-and-stereotypes-hold-the-rules-templates-hold-only-the-page]]"]
tags: [quality-requirement]
dimensions: [maintainable]
priority: must
testable: true
---

# Every fact in one place

**Q42 dimensions.** Maintainable. Each fact about the method is stated once, or a second copy is checked.

**Scenario (Q42 quality scenario).**
- **Source.** A [[STK-008-founders-and-maintainers|maintainer]].
- **Stimulus.** They add a field to a type.
- **Environment.** Normal evolution of the [[DT-027-metamodel|metamodel]].
- **Response.** They change only the type's own files, and the automatic consistency check ([[FR-041-check-the-metamodel-for-consistency|FR-041]]) names every file they forgot.
- **Measure.** Each fact is stated once, or, where a second copy is deliberate, the check verifies that both agree. Every forgotten file is named.

**Applies to.** [[FR-041-check-the-metamodel-for-consistency|FR-041]].
**Tensions.** [[QR-010-small-agent-context|QR-010]]: an agent should find what it needs on the pages it loads anyway, which can call for a second copy. [[DR-044-types-and-stereotypes-hold-the-rules-templates-hold-only-the-page|DR-044]] allows one in the metamodel when the check guards it, and on wiki pages only where a relation declares its reverse as stored.
