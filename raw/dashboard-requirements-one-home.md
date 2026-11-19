# Dashboard requirements: one home in systems42-dashboard

2026-11-19 — summary of [issue #49](https://github.com/systems42-org/meta/issues/49), a sub-issue of [#38](https://github.com/systems42-org/meta/issues/38) (point 1, "Requirements are still duplicated"). Drafted by Claude from the conversation with Peter Gerstbach; to be read and edited by him before capture.

## Decision

The dashboard's requirements live in `systems42-dashboard`, as DR-005 there already states. `meta` keeps none of them. Wherever #38 offers the alternative of keeping them in `meta` (scoped IDs such as `FR-DASH-001`), that alternative is dropped.

## Rules

- Where both repositories cover a topic, the finer structure in `systems42-dashboard` wins and the coarser `meta` page is removed.
- What exists only in `meta` and is missing in the dashboard is created new in `systems42-dashboard`, via grilling and capture there.
- Decision records that are really requirements (see ISS-018) become FRs or constraints in the dashboard repository.
- Stakeholders stay in both repositories for now. Duplicates are accepted; synchronising them is later work.
- Removed IDs are never reused. The CHANGELOG lists them as retired.
- BB-001 stays in `meta` as a black box and points to the dashboard repository by URL. Wikilinks do not resolve across repositories, so cross-repository references are plain GitHub URLs. Real cross-repository links belong to ISS-006.

## Candidate scope in `meta`

Not yet confirmed. A comparison table decides for each page whether it is covered, a gap or a conflict before anything is deleted.

- Functional requirements: FR-011, FR-012, FR-013, FR-034. FR-010 stays (see below).
- Decision records: DR-022, DR-023, DR-024, DR-025, DR-032, DR-033.
- Quality requirement: QR-004.
- Links to fix: FR-022, QR-003, FR-029, BB-001 (its `location:` points to `_system/apps/dashboard/`, which no longer exists).

## Comparison result (2026-11-19, comment on #49)

- **FR-010 stays in `meta`** as the product-level feature (BB-001 has it as its only driver). Its text is shortened and points to the dashboard repository by URL instead of naming DR-022 to DR-033 and its children.
- Partly covered or gap, to be removed once the gap is captured in `systems42-dashboard`: FR-011, FR-012, FR-013, FR-034, QR-004, DR-022, DR-023, DR-025, DR-032, DR-033.
- **Stays in `meta`:** DR-024. It is a method decision (brand requirements as constraint, FR and QR), valid for every Systems42 project. Its dashboard-specific parts are checked once more before the PR.
- New in `systems42-dashboard`, about 9 to 11 pages: FRs for hiding sections per session (from FR-011 and DR-033), the hierarchy diagram (FR-012), hiding references and metadata (FR-013), delivery status (FR-034), self-shutdown, who is here and Disconnect all (DR-022), joining by QR code and source chips (DR-025), ⌘K and the five-entry nav (DR-032); one QR for current browsers (QR-004); two DRs for the shutdown mechanism (DR-022) and the term network (DR-023).

## Decisions from the comparison

- The two DRs are kept because both weighed real alternatives and are costly to change. Implementation details (gunicorn, SIGTERM, fonts, QR library) are not carried over; they live in code and git history.
- Conflict on the hide list: DR-033 writes `_system/dashboard.yaml` into the repository, while `systems42-dashboard` DR-002 moves the view out of it (CON-002). The dashboard repository wins. FR-011 is rewritten there with the storage location left open, and a new issue in `systems42-dashboard` tracks that question once the capture runs.
- FR-010 stays (decided 2026-11-19): shortened, links to the dashboard repository by URL; its `Children` list goes, since FR-011 to FR-013 and FR-034 move.
- "Yoda" (first connected client) is dropped in favour of the Keyholder (the person who started the app).

## Steps

1. Comparison table, page by page (done, see above).
2. Capture the gaps in `systems42-dashboard` (own source there, grilling first).
3. Remove in `meta` via PR; update index, log and CHANGELOG.
4. Run the metamodel lint and the tests.
