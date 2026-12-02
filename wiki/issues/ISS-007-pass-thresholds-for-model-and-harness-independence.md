---
id: ISS-007
type: issue
title: How many models and harnesses must pass QR-001/QR-002?
status: resolved
created: 2026-10-07
updated: 2026-12-02
sources: ["[[SRC-004-additional-requirements]]"]
related: ["[[QR-001-model-independence]]", "[[QR-002-harness-independence]]"]
tags: [issue]
severity: minor
kind: question
raised-by: agent
resolved: 2026-12-02
---

# How many models and harnesses must pass QR-001/QR-002?

**What's unresolved.** Both quality requirements now have a result criterion
(the reference capture passes the audit without contradictions), but no pass
threshold: how many of the named harnesses (Claude Code, Copilot, Codex, AGY,
OpenCode) and how many models (frontier and local) must pass. Without it, both
stay `testable: false`. The human left this open (2026-10-07).

**Affects.** [[QR-001-model-independence|QR-001]], [[QR-002-harness-independence|QR-002]].

**Context / evidence.** The human observed a Claude Sonnet run ignoring the req42
PAM structure — behaviour across models is not yet known, so a threshold set now
would be a guess.

**Options.**
1. All five harnesses; at least one frontier model per vendor named plus one local LLM — strict, maximises the compatibility claim.
2. A "reference set" (e.g. 3 harnesses, 2 frontier models, 1 local LLM), revisited each release — pragmatic.
3. Decide after a first cross-model/cross-harness trial run — evidence-based.

**Resolution.** Option 2, decided by the human on 2026-12-02: a reference set,
revisited at each release. Harnesses: Claude Code, Codex and OpenCode.
Models: two frontier models of different vendors and one local LLM. The
reference capture must pass in every combination run. A first cross run
confirms the set. [[QR-001-model-independence|QR-001]] and
[[QR-002-harness-independence|QR-002]] are now `testable: true`.
