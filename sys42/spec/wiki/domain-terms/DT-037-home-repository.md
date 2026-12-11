---
id: DT-037
type: domain-term
title: Home repository
status: draft
created: 2026-12-11
updated: 2026-12-11
sources: ["[[SRC-049-how-systems42-is-delivered-installed-into-a-repository]]"]
related: ["[[DT-001-living-spec]]", "[[DR-048-one-living-spec-per-system-in-a-home-repository]]", "[[FR-053-name-the-code-repositories-a-spec-covers]]"]
tags: [domain-term]
aliases: []
translations: {}
bounded-context: Systems42
agreed: false
stereotype:
---

# Home repository

**Definition.** The one repository that holds a system's [[DT-001-living-spec|living spec]]; it may hold code too.

**In context.** A system has one home repository however many repositories its code spans ([[DR-048-one-living-spec-per-system-in-a-home-repository|DR-048]]). The spec names the other repositories it covers ([[FR-053-name-the-code-repositories-a-spec-covers|FR-053]]).

**Distinguish from.** A *code repository* holds code of the system and is named by the spec. The home repository is a code repository too when it holds code. A home repository without code is a standalone spec.
