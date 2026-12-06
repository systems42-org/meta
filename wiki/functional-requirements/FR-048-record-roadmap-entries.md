---
id: FR-048
type: functional-requirement
title: Record roadmap entries
status: draft
created: 2026-12-06
updated: 2026-12-06
sources: ["[[SRC-047-record-roadmap-entries]]"]
related: ["[[FR-044-record-project-resources-and-teams]]", "[[ISS-005-req42-assets-and-teams-excluded-without-rationale]]", "[[DR-046-roadmap-owns-release-assignments]]"]
tags: [functional-requirement]
stereotype: agile
level: story
parent: ["[[FR-045-requirements-documentation-req42]]"]
building-blocks: []
priority: Must
release: unscheduled
lane: backbone
order:
goal: []
delivery:
delivery-checked:
---

# Record roadmap entries

## Story

As a [[STK-003-product-owners|product owner]], I want **to record planned deliverables in R5 (Roadmap)** so the team can see what will be delivered, who is responsible, and when.

**Acceptance criteria.** > follows [[acceptance-criteria]]

- Given a planned deliverable, when Capture records it in R5 (Roadmap), then its entry describes what will be delivered and links either to functional requirements or to architecture building blocks.
- Given delivery plans for an exact day, a month, a quarter, or a year, when Capture records them, then each entry preserves its stated precision for chronological ordering. An entry can leave its delivery timing open.
- Given a named person or team responsible for a deliverable, when Capture records the entry, then it links to the existing stakeholder or team resource page if available and otherwise names the person or team in prose. An entry can also leave responsibility open.
- Given an entry that draws on project resources, when Capture records it, then `uses` links the relevant resources from R4 (Resources & Teams), independently of who is responsible for delivery.
- Given a story assigned to a release entry, when a reader views the [[projection.story-map|story map]], then the story appears under that release using the roadmap assignment. If two release entries assign the same story, Systems42 reports the conflict. Other roadmap entries may also refer to the story.
- Given a project with legacy story `release` values, when it adopts roadmap-based assignments, then a one-time migration links the stories to the matching release entries. It creates draft entries for missing named releases and leaves unknown delivery dates and responsibility open. Stories marked `backlog`, `unscheduled`, or with an empty value remain unplanned.

## Hierarchy

- **Parent:** [[FR-045-requirements-documentation-req42|Requirements documentation (req42)]].

The resource links depend on [[FR-044-record-project-resources-and-teams|R4 (Resources & Teams)]]. [[DR-046-roadmap-owns-release-assignments|The release-assignment decision]] explains the source of the story map. The [[SRC-047-record-roadmap-entries#Closing round|closing round]] records priority.
