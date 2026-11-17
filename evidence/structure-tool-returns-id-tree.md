---
name: A code-structure tool returns a depth-limited tree of ids, not code
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
A structure tool walks the code graph up or down from named entities to a chosen depth, filtered by node and edge type, and returns a compact indented tree of ids; a separate tool fetches the code.

## Sources
- notes/items/gh-gersteinlab-locagent.md: LocAgent explore_tree_structure in dependency_graph/traverse_graph.py
- notes/items/arxiv-org-abs-2503-09089.md: explore_tree_structure takes a direction (upstream, downstream or both), a hop count and entity and edge filters, and prints an indented tree, not JSON

## History
- 2026-11-16 b66: created from the LocAgent repo study
- 2026-11-16 b66: Sources line from the LocAgent paper
