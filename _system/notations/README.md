# Project-specific requirement notations

Add one Markdown file per project-specific FR notation here. Each file uses
`type: metamodel`, `construct: notation`, and the same fields as the built-in
notation definitions under `_system/metamodel/notations/`: `name`, `levels`,
`fields`, `anchors`, and `body`. Names must be unique across built-in and
project-specific notations. The default `agile` notation is used when no
project-specific default is configured.

`make sync` preserves this directory. Project-specific notation files are not
harvested back into the Systems42 product repository.
