---
id: QR-009
type: quality-requirement
title: Translatable
status: draft
created: 2026-12-01
updated: 2026-12-01
sources: ["[[SRC-042-requirements-for-types-and-templates]]"]
related: ["[[DT-027-metamodel]]", "[[QR-010-small-agent-context]]"]
tags: [quality-requirement]
attribute: portability
priority: must
testable: false
---

# Translatable

**Quality attribute.** Portability (ISO 25010: adaptability). The method is easy to translate into another language.

**Scenario (ATAM style).**
- **Source.** A translator.
- **Stimulus.** They add a new language to the method.
- **Environment.** The method as shipped in English.
- **Response.** They translate the method's text and change nothing else.
- **Measure.** Only text a reader sees is translated. No structure, field or rule has to be rebuilt.

> [!note] Stub
> To be detailed from [meta#65](https://github.com/systems42-org/meta/issues/65).

**Applies to.** The [[DT-027-metamodel|metamodel]] and its page templates.
**Tensions.** More languages must not enlarge an agent's context ([[QR-010-small-agent-context|QR-010]]).
