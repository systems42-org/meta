---
id: SRC-050
type: source
title: Check skill names and descriptions against the Agent Skills spec
status: captured
created: 2026-12-12
updated: 2026-12-12
tags: [source]
source-type: document
origin: raw/captured/check-skill-names-and-descriptions.md
captured: 2026-12-12
sha256: 87f70ddf7aeacf16b90ca925e637a33646eb9281d071564fee1ba3eaa62ac3e8
captured-pages: ["[[FR-055-keep-every-skill-loadable-by-its-harness]]"]
---

# Check skill names and descriptions against the Agent Skills spec

[meta#202](https://github.com/systems42-org/systems42/issues/202): the Agent Skills spec limits a skill's name and description, agents that enforce it skip a skill that breaks them, and `make test` should check it.

## Closing round
No questions.

## Decisions in the opening round
- One story under [[FR-040-evolve-the-method]], priority Should.
- The check also enforces the spec's limit of 64 characters on a skill's name, which the issue does not ask for.
