---
id: QR-001
type: quality-requirement
title: Model independence
status: draft
created: 2026-10-07
updated: 2026-12-02
sources: ["[[SRC-004-additional-requirements]]", "[[SRC-042-requirements-for-types-and-templates]]"]
related: ["[[QR-002-harness-independence]]", "[[QR-010-small-agent-context]]", "[[DT-002-starter-kit]]", "[[ISS-003-standard-definition-for-review-ready-spec]]", "[[ISS-007-pass-thresholds-for-model-and-harness-independence]]"]
tags: [quality-requirement]
attribute: portability
priority: should
testable: true
---

# Model independence

**Quality attribute.** Portability (ISO 25010: adaptability) — Systems42 is not
bound to one LLM vendor.

**Scenario (ATAM style).**
- **Source.** A team adopting Systems42.
- **Stimulus.** The team runs Systems42 with a different LLM — another frontier
  model (e.g. Claude, Mistral, Gemini) or a locally hosted LLM.
- **Environment.** Normal use of the [[DT-002-starter-kit|Starter Kit]] in a
  supported harness ([[QR-002-harness-independence|QR-002]]).
- **Response.** The reference capture (one example source → wiki pages)
  completes without changes to Systems42 beyond model configuration.
- **Measure.** The resulting wiki **passes the audit without contradictions**
  (cf. [[ISS-003-standard-definition-for-review-ready-spec|ISS-003]]) — not an
  identical result (human decision, 2026-10-07). It passes with every model of
  the reference set, revisited at each release: Claude Code, Codex and
  OpenCode as harnesses, two frontier models of different vendors and one
  local LLM. A first cross run confirms the set (human decision, 2026-12-02,
  [[ISS-007-pass-thresholds-for-model-and-harness-independence|ISS-007]]).

> [!note] Evidence
> The human observed that a run with Claude Sonnet ignored the req42 [[PAM]]
> structure (2026-10-07) — models differ in how faithfully they follow the
> method, and how weaker models behave is still unknown. The audit must
> therefore check anchor conformance, not just contradictions.

**Applies to.** The Starter Kit and the capture workflow (no FR pages yet).
**Tensions.** Weaker local models may lower output quality — trades off against
[[GOAL-002-reliable-specifications-faster|GOAL-002]]. Smaller models also have
smaller context windows; [[QR-010-small-agent-context|QR-010]] sets the context
budget for them.
