---
name: Key each instruction segment by a hash of its heading path and text
kind: technique
attached_to:
  - {to: propagate-invalidation, as: technique}
---
Split an instruction file into leaf segments keyed by a hash of heading path plus text, so regenerating derived checks touches only the sections that were edited.

## Sources
- notes/items/arxiv-org-abs-2603-00822.md: src/markdown_chunks.py and src/stable_id.py

## History
- 2026-11-16 b41: created from the ContextCov paper
