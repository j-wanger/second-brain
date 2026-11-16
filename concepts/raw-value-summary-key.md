---
name: Store raw text; use summaries only to find it
aliases: [summary as key, raw as value]
kind: pattern
parent: derived-knowledge-checkable-against-origin
hubs:
  - {hub: agent-memory, edge: used_for, part: "what to store as the memory value vs the lookup key", conditions: "fact extraction needs an LLM call per session", evidence: "LongMemEval: summaries/facts as values hurt; raw text plus extracted facts as keys +9.4% recall, +5.4% accuracy", cost: "indexing calls"}
relations:
  - {to: small-always-loaded-layer, type: supports, why: "index points to content rather than replacing it"}
---
In retrieval, return the raw text. Summaries and extracted facts lose information, so they serve only as extra keys that lead back to it.

## Implementations
- notes/items/arxiv-org-abs-2410-10813.md: LongMemEval keys built from raw text plus extracted user facts beat facts alone; summary values lost accuracy

## History
- 2026-11-15 b1: created from LongMemEval, partial overlap with derived-knowledge-checkable-against-origin
- 2026-11-15 b2: relation added to note-what-the-record-lacks (partial overlap)
- 2026-11-15 s1: overlaps turned into parent derived-knowledge-checkable-against-origin; sibling overlap with note-what-the-record-lacks dropped (shared part is the parent); project content moved to consumption layer
