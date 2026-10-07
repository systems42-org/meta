---
id: QR-002
type: quality-requirement
title: Harness independence
status: draft
created: 2026-10-07
updated: 2026-10-07
sources: ["[[SRC-004-additional-requirements]]"]
related: ["[[QR-001-model-independence]]", "[[GLO-002-starter-kit]]", "[[ISS-003-standard-definition-for-review-ready-spec]]", "[[ISS-007-pass-thresholds-for-model-and-harness-independence]]"]
tags: [quality-requirement]
attribute: compatibility
priority: should
testable: false
---

# Harness independence

**Quality attribute.** Compatibility (ISO 25010: interoperability / co-existence)
— Systems42 runs inside the mainstream agentic coding harnesses.

**Scenario (ATAM style).**
- **Source.** A team adopting Systems42.
- **Stimulus.** The team uses Systems42 in its harness of choice: Claude Code,
  GitHub Copilot, Codex, AGY, or OpenCode.
- **Environment.** Normal use of the [[GLO-002-starter-kit|Starter Kit]].
- **Response.** The reference capture (one example source → wiki pages)
  completes without changes to Systems42 beyond harness-specific configuration.
- **Measure.** The resulting wiki **passes the audit without contradictions**
  (as in [[QR-001-model-independence|QR-001]]). *Open:* how many of the named
  harnesses must pass — [[ISS-007-pass-thresholds-for-model-and-harness-independence|ISS-007]].

> [!assumption] "AGY" most probably means Google Antigravity — the human is not
> certain either (2026-10-07).

**Applies to.** The Starter Kit and the capture workflow (no FR pages yet).
**Tensions.** Harness-specific features (skills, hooks) vs. a lowest common
denominator across harnesses.

> [!note] Not compatibility targets
> BMAD and OpenSpec are **competitors / similar tools**, not systems Systems42
> must be compatible with (human decision, 2026-10-07).
