---
name: Deduplicate entities by a ladder with the model last
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Match a new entity against stored ones by exact normalized name, then identity properties, then MinHash/LSH at Jaccard >= 0.9 gated by a character-entropy threshold (1.5) and minimum length; call a model only for what remains.

## Sources
- notes/items/gh-getzep-graphiti.md: Graphiti utils/maintenance/dedup_helpers.py
- sources/repos/getzep__graphiti.md: dedup_helpers.py escalates names with several exact matches to the model; fact dedup skips the model when the normalized fact text and endpoints already exist, only appending provenance (unmeasured)

## History
- 2026-11-17 b71: created from Graphiti
- 2026-11-17 b127: Sources line from the Graphiti repo study; statement unchanged
