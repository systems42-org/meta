---
id: QR-008
type: quality-requirement
title: Safe evolution of derived projects
status: draft
created: 2026-12-01
updated: 2026-12-02
sources: ["[[SRC-042-requirements-for-types-and-templates]]"]
related: ["[[FR-042-carry-method-changes-into-derived-projects]]", "[[DT-002-starter-kit]]"]
tags: [quality-requirement]
dimensions: [flexible, operable]
priority: must
testable: true
---

# Safe evolution of derived projects

**Q42 dimensions.** Flexible, operable. A new version of the method replaces the old one in an existing project.

**Scenario (Q42 quality scenario).**
- **Source.** A [[STK-008-founders-and-maintainers|maintainer]] who restructured the method.
- **Stimulus.** Sync brings the new method version into a project.
- **Environment.** The project has its own changes to product files, such as its language setting.
- **Response.** Sync keeps those changes or reports them.
- **Measure.** No project change is lost silently.

**Applies to.** [[FR-042-carry-method-changes-into-derived-projects|FR-042]].
**Tensions.** None known.
