---
version: "0.5"
---

# Metamodel version

The version of this metamodel. A dashboard release lists the versions it
supports and warns when the wiki's version is not among them.

**When the version goes up.** One step whenever a dashboard or a synced
project has to react: a type, field, relation, framework block or projection
is added, removed or renamed. Wording, examples and documentation do not
change the version. Each step gets an entry in `CHANGELOG.md` that names what
changed.

**History.**
- 0.5 (2026-12-02): `label_de` on types and `title_de` on framework blocks
  are removed. The product is English (meta#65).
- 0.4 (2026-12-02): the optional universal field `translations` and the field
  kind `map` (meta#143).
- 0.3 (2026-12-02): `stereotypes:` leaves the type pages (the `stereotype`
  field's values are the list), the deployment node loses `drivers:`, and the
  projection `governed-by` is renamed `concepts-applied` (meta#106).
- 0.2 (2026-12-02): sections renumbered (meta#114), `diagram` replaces
  `activity-model`, `shows` replaces `actors` (DR-042), `old_prefixes` on type
  pages, `links` and `docs` on framework pages, Q42 `dimensions` replace the
  ISO 25010 `attribute` on quality requirements (meta#35).
- 0.1: the first explicit metamodel (DR-035).
