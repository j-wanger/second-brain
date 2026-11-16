---
name: Keep or drop a rule's doc line by how often its check fails
kind: technique
attached_to:
  - {to: knowledge-moves-between-layers, as: technique}
---
Log one line per blocking finding. Give a rule that fails three or more times a pointer in the docs, and drop the doc line of a rule that never failed.

## Sources
- notes/items/gh-clirimajeti-codemyrules.md: advice in one tool's docs; not measured

## History
- 2026-11-16 b14: created from codemyrules
