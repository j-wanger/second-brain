---
name: A token-compressed context format scored lower than plain JSON
kind: finding
attached_to:
  - {to: represent-prompt-data-for-the-model, as: evidence+}
---
A compressed variant of a graph pasted into the prompt (path lookup tables, short key aliases) scored lower than the plain JSON, according to the authors' own code comment.

## Sources
- notes/items/arxiv-org-abs-2601-10112.md: RIG core/rig.py _optimize_json_for_llm; an unpublished code comment, weak evidence

## History
- 2026-11-17 b74: created from RIG (2601.10112)
- 2026-11-19 b169: moved from keep-loaded-context-small to represent-prompt-data-for-the-model (consolidation): a compact prompt format scored lower than plain JSON
