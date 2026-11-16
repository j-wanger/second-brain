---
name: Verbatim retrieval matched a memory system at a fiftieth of the cost
kind: finding
attached_to:
  - {to: raw-value-summary-key, as: evidence+}
  - {to: cost-beside-accuracy, as: evidence+}
---
On LongMemEval-S, verbatim RAG matched Mem0 on 88 matched questions (73.9% vs 72.7%, p=1.0) at $0.01 and about 60 seconds of ingest against $0.50+ and about 120 minutes; an agent-written scratchpad scored 42.0% against RAG's 47.2%.

## Sources
- notes/items/arxiv-org-abs-2606-29914.md: MemDelta Tables 3, 6, 7; one run per cell; Mem0 covered 2 of 6 question types; synthetic chat recall with high word overlap

## History
- 2026-11-16 b11: created from MemDelta
