---
id: ACT-003
type: diagram
title: Resolve open Issues and update the spec
status: draft
created: 2026-10-16
updated: 2026-12-02
sources: ["[[SRC-010-clarify-loop-definition]]", "[[SRC-013-implement-loop-definition]]"]
related: ["[[DT-020-resolve]]", "[[ACT-001-capture]]", "[[ACT-002-inspect]]", "[[FR-028-resolve-open-issues-with-the-ai]]", "[[ISS-008-clarify-loop-is-referenced-but-undefined]]", "[[ISS-009-inspect-vocabulary-collides-with-constraint-type]]", "[[FR-029-implement-requirements]]", "[[FR-033-warn-on-changes-to-delivered-requirements]]", "[[ISS-022-rename-the-clarify-loop-to-resolve]]"]
tags: [diagram]
aliases: [ACT-003-clarify, Clarify open Issues and update the spec]
diagram-type: activity
syntax: plantuml
shows: ["[[DT-020-resolve]]", "[[ACT-002-inspect]]", "[[FR-028-resolve-open-issues-with-the-ai]]", "[[FR-033-warn-on-changes-to-delivered-requirements]]"]
---

# Resolve open Issues and update the spec

**Trigger.** A human wants to improve the existing spec, by deciding open Issues or by providing new rules or guardrails.

```plantuml
@startuml
|AI|
start
:Present the spec and the list of Issues, as a dashboard;
|Human|
:Pick an Issue and discuss it with the AI;
:Decide what to do with the Issue;
|AI|
if (Human's decision?) then (update the spec or the rules)
  :Update the spec, or the rules and guardrails, as asked;
  note right
    Changed rules apply from the next Inspect on.
  end note
  if (A functional requirement with delivery implemented or partial changed?) then (yes)
    :Warn the human: its delivery becomes outdated and needs an implementation check;
  endif
  :Mark the Issue resolved;
elseif (Not act on it?) then (yes)
  :Mark the Issue wontfix;
else (nothing settled)
  :Leave the Issue open and the spec unchanged;
endif
stop
@enduml
```

**Outcome.** The discussed Issue is settled in the spec (or its rules). The Issue is `resolved`, or `wontfix` when the human decides not to act on it.

**Related.** [[DT-020-resolve]]. Fed by [[ACT-001-capture]] (input that fits no chapter) and [[ACT-002-inspect]] (findings). Product behaviour: [[FR-028-resolve-open-issues-with-the-ai]]. Delivery warning: [[FR-033-warn-on-changes-to-delivered-requirements]].

> [!assumption]
> The step "Update the spec" is implied by "humans ask the AI to update the spec"; the source lists three steps. Which stakeholder roles may run Resolve, and whether the human may pick an Issue outside the dashboard, is not stated. Marking the Issue resolved is assumed, not stated.
