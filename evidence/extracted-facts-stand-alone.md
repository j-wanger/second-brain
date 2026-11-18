---
name: Extract each memory fact to stand alone without its source
kind: technique
attached_to:
  - {to: memory-index-retrieve-read, as: technique}
---
Tell the extraction model it writes an agent's long-term memory whose source conversation will be gone, so each fact must stand alone: one plain sentence, entity names instead of pronouns, specific details kept.

## Sources
- sources/repos/getzep__graphiti.md: graphiti_core/prompts/extract_nodes_and_edges.py and the C2 spec; unmeasured apart from extraction-prompt-probe-gain-gold-flat

## History
- 2026-11-17 b127: created from the Graphiti repo study
