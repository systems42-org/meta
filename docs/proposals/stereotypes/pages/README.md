# Real pages after the change

Four existing wiki pages, as they would look after DR-044 and the migration.
Each file name starts with the project the page comes from. They are copies
for reading; their links point into their own projects and do not resolve here.

| Page | Before | After | What changed |
|---|---|---|---|
| [meta GOAL-001](meta.GOAL-001-systems42-vision.md), a vision | `parent: []`, `metric:`, `baseline:`, `target:`, `horizon:`, all empty | gone | the migration removes empty keys that belong only to objectives |
| [meta FR-041](meta.FR-041-check-the-metamodel-for-consistency.md), an agile story | `notation: agile` | `stereotype: agile` | one key renamed |
| [shop-example FR-001](shop-example.FR-001-order-book-for-delivery.md), a use case at kite level | `notation: "use-case"` | `stereotype: use-case` | one key renamed |
| [isaqb-atrium FR-002](isaqb-atrium.FR-002-export-dates-to-calendar.md), a story from before DR-038 | `stereotype: story` | `stereotype: agile` and `level: story` | two migrations: `migrate-requirements` makes it `notation: agile` + `level: story`, then `migrate-stereotypes` renames the key |

## What this shows

- **Pages hardly change.** The body stays as it is. On an FR page, one
  frontmatter key is renamed. Visions and plain terms lose empty keys that
  belong to other stereotypes.
- **The big change is behind the pages:** where templates and metamodel pages
  live, what they are called, and what the check verifies.
- **The old and the new `stereotype:` on an FR look alike.** Before DR-038,
  `stereotype:` on an FR held the level (`story`); after DR-044 it holds the
  stereotype (`agile`). `migrate-requirements` must therefore recognise an old
  page by its value (`epic`, `feature`, `story`), not by the key alone, or it
  would treat every migrated page as old.
- The atrium page still carries a template comment
  (`<!-- follows [[acceptance-criteria]] -->`). Under DR-044 a template has no
  such comment, so new pages no longer pick one up.
