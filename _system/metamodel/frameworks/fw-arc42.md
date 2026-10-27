---
type: metamodel
construct: framework
name: arc42
aliases: [fw-arc42]
area: architecture
blocks:
  - {id: A1, title: "Solution Strategy", title_de: "Lösungsstrategie", types: [], scope: planned}
  - {id: A2, title: "Building Block View", title_de: "Bausteinsicht", types: [building-block], scope: in}
  - {id: A3, title: "Deployment View", title_de: "Verteilungssicht", types: [], scope: planned}
  - {id: A4, title: "Runtime View", title_de: "Laufzeitsicht", types: [], scope: planned}
  - {id: A5, title: "Crosscutting Concepts", title_de: "Querschnittliche Konzepte", types: [], scope: planned}
---

# Framework: arc42

The architecture cabinet. A2 (Building Block View) holds [[type-building-block]];
the other sections are `scope: planned`: adding them means new `types/type-*.md`
pages, templates and wiki folders, and filling the `types` lists here — the
meta-meta level does not change. Section 9 (decisions) lives in commons C7.
