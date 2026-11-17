---
name: A failed lookup returns nearest candidates, not an error
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
When the agent names an entity that does not exist, the lookup tool returns the nearest "did you mean" candidates from a search index instead of an error.

## Sources
- notes/items/gh-gersteinlab-locagent.md: LocAgent _validate_graph_explorer_inputs, BM25 candidates; unmeasured

## History
- 2026-11-16 b66: created from the LocAgent repo study
