# Stress-test scenarios for the implement loop

The shared test set for every implement-loop draft in `drafts/`. Each draft
plays every scenario through concretely: what the human does, what the AI
does, which files change, what Obsidian and the dashboard show afterwards, and
where the approach breaks. Keep the numbers when referring to a scenario.

1. **A step or acceptance criterion is added** to an already implemented
   requirement. *(spec moves)*
2. **An implemented use case is split into two** for readability, with no
   change in behaviour. *(spec moves)*
3. **An implemented requirement is no longer needed.** *(spec moves)*
4. **Refactoring or splitting a component.** Assumes arc42 exists: an
   implemented component is refactored, or split into two components.
   *(code moves)*
5. **The vault is not under git.** *(environment)*
6. **Code changes outside the loop.** A manual hotfix, another session, or a
   later change alters or breaks the behaviour of an implemented requirement,
   while the requirement itself stays unchanged. *(code moves)*
7. **A merged change is reverted** (e.g. `git revert` of its PR). The
   requirement and the trace still say "implemented", but the code is gone.
   *(code moves)*
8. **Partial delivery.** Only some acceptance criteria of a requirement are
   built, or a feature is delivered over several PRs. *(delivery in progress)*
9. **The requirement is edited while its change is approved but not yet
   merged.** The plan goes stale mid-flight. *(delivery in progress)*
10. **Two parallel changes** on different branches touch the same requirement
    or the same files: merge order, ID collisions (ISS-017).
    *(delivery in progress)*
11. **Cross-cutting.** One quality requirement or constraint is realised
    across many files; one file serves many requirements. *(shape of the
    trace)*
12. **Two requirements are merged into one** — the inverse of scenario 2.
    *(spec moves)*
13. **Re-parenting or re-numbering.** A requirement moves under another parent
    or another building block (FR-021), or the ID scheme changes (block-scoped
    IDs, FR-020). *(spec moves)*
14. **Export to a new project.** The Starter Kit ships the built skills and
    templates (ADR-0031), but the new vault has none of Systems42's
    requirements. What happens to the trace? *(environment)*
15. **Code with no requirement behind it.** Existing deliverables nobody
    specified ("orphan" deliverables), and GOAL-004's spec-first ratio.
    *(shape of the trace)*
16. **The AI claims "pass" wrongly.** How far can a human trust the evidence a
    run records, and how would a wrong claim be noticed? *(trust)*

Added after the first scorecard (proposed by the judge):

17. **Notation change without behaviour change.** A story is rewritten as EARS
    sentences or as a Cockburn use case (FR-024 to FR-026). Like scenario 2,
    but every element changes form, so word-for-word, fingerprint and anchor
    matching all break at once. *(spec moves)*
18. **Trace-schema migration.** The fingerprint rule, the parser for criteria
    and steps, or a template heading such as "Acceptance criteria" changes.
    Does every requirement turn outdated at once, and how is the mass
    re-baseline approved? *(environment)*
19. **Deliberate code-first change.** An intended hotfix changes behaviour,
    and the spec is captured afterwards. Scenario 6 covers *unintended* drift;
    this is the negative case of GOAL-004's spec-first ratio, and it must be
    recorded honestly, not as a normal run. *(code moves)*
20. **Harvest back.** Method work done with implement in a spawned project
    returns through `new-project.sh harvest` (ADR-0031). Scenario 14 asks what
    ships out; what happens to the project's trace on the way back?
    *(environment)*
21. **One-off criteria.** A criterion is true once, e.g. "when this feature
    ships, existing ADRs have been reviewed" (FR-009). How is it treated
    after the release? *(shape of the trace)*
22. **Abandoned or crashed run.** A run stops after some deliverables are
    written but before the check and the record. What is left on the branch
    or in the working tree (especially without git), and what does the state
    show? *(delivery in progress)*
23. **A different model or harness re-runs a check.** Is a "pass"
    reproducible across models (QR-001, QR-002, ISS-007), and does the record
    say which model produced it? *(trust)*
24. **Non-file deliverables.** A deliverable is a setting, a release tag or a
    published Starter Kit version rather than a file in the repository.
    *(shape of the trace)*
