---
name: Store raw text; use summaries only to find it
aliases: [summary as key, raw as value]
kind: pattern
state: proposed
hubs:
  - {hub: agent-memory, edge: used_for, part: "what to store as the memory value vs the lookup key", conditions: "fact extraction needs an LLM call per session", evidence: "LongMemEval: summaries/facts as values hurt; raw text plus extracted facts as keys +9.4% recall, +5.4% accuracy", cost: "indexing calls"}
  - {hub: na-na, edge: applies_to, part: "gene: add a summary index pointing to the raw module doc, not replace the doc", conditions: null, evidence: "inferred, untested in code tasks", cost: null}
relations:
  - {to: derived-knowledge-checkable-against-origin, type: overlaps, why: "shared: a summary does not replace its origin and must point to it; differs: this is about retrieval accuracy, that one about correcting errors later"}
  - {to: small-always-loaded-layer, type: supports, why: "index points to content rather than replacing it"}
  - {to: note-what-the-record-lacks, type: overlaps, why: "shared: the raw record stays the source of truth; differs: this one uses summaries as lookup keys, that one limits notes to what the record cannot show"}
---
Keep the original text as what is stored and returned. Summaries and extracted facts lose information, so use them only as extra keys that lead back to the raw text.

## Implementations
- notes/items/arxiv-org-abs-2410-10813.md: LongMemEval keys built from raw text plus extracted user facts beat facts alone; summary values lost accuracy

## History
- 2026-11-15 b1: created from LongMemEval, partial overlap with derived-knowledge-checkable-against-origin
- 2026-11-15 b2: relation added to note-what-the-record-lacks (partial overlap)
