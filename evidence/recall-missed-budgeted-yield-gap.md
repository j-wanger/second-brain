---
name: "Recall at 20 did not predict what fit in a context budget"
kind: finding
attached_to:
  - {to: budgeted-context-yield, as: evidence+}
---
A repository map had slightly higher Recall@20 than an embedding retriever (0.6367 vs 0.6143) but far lower gold coverage within an 8k-character budget (0.0592 vs 0.2516).

## Sources
- sources/repos/eyuansu62__agent-retrieval-bench.md: 287 samples, one run per model; the older character-based 8k estimate, not the later token-based yield; the gap is not explained

## History
- 2026-11-23 b177: created from Agent Retrieval Bench note item 14 (measurement lens)
