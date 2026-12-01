---
id: QR-010
type: quality-requirement
title: Small agent context
status: draft
created: 2026-12-01
updated: 2026-12-01
sources: ["[[SRC-042-requirements-for-types-and-templates]]"]
related: ["[[QR-001-model-independence]]", "[[QR-009-translatable]]", "[[FR-022-hierarchical-sub-indexes]]"]
tags: [quality-requirement]
attribute: performance
priority: could
testable: true
---

# Small agent context

**Quality attribute.** Performance efficiency (ISO 25010: resource utilisation). An agent loads only what its task needs.

**Scenario (ATAM style).**
- **Source.** A team running Systems42 with a smaller, locally hosted model ([[QR-001-model-independence|QR-001]]).
- **Stimulus.** The agent runs a workflow, for example a capture.
- **Environment.** A reference model of the class Gemma 4 26B (e.g. `gemma4:26b-nvfp4` via Ollama), run locally with a practical 64K context window.
- **Response.** The agent loads only the method files the task needs: schema, workflow, skills, the type pages and templates it touches.
- **Measure.** These method files stay under 32,000 tokens. They do not grow with languages, types or notations the run does not touch. Today a capture loads about 18,400 tokens.

**Applies to.** All workflows.
**Tensions.** The index is wiki content and stays outside the budget, but it grows with the wiki; [[FR-022-hierarchical-sub-indexes|FR-022]] answers that. More languages ([[QR-009-translatable|QR-009]]) must not enlarge the context.

> [!note] Priority
> Could: today only frontier models are used (human decision, 2026-12-01).
