---
name: Keep separators in typed keyword queries
aliases: [AND plus prefix, compound-term phrases]
kind: technique
attached_to:
  - {to: hybrid-retrieval, as: technique}
---
For a typed keyword query, AND the terms, prefix-match plain terms, and turn terms with separators (IDs, file paths, versions) into adjacent phrases. Two past bugs deleted separators instead, and searches returned nothing, silently.

## Sources
- notes/items/gh-tobi-qmd.md: qmd's buildFTS5Query; tighter matching than OR is inferred, not measured

## History
- 2026-11-16 b8: created from qmd
