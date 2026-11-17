---
name: Memory systems differed in what they retrieved, not in how they used it
kind: finding
attached_to:
  - {to: separate-retrieval-from-use, as: evidence+}
  - {to: raw-value-summary-key, as: evidence+}
---
Across memory systems, coverage (sufficient evidence retrieved) ranged 19-45% while utilization (accuracy given it) stayed 80-90%; a gold-informed oracle over a transformed store stayed 7.6-29.4 points below raw evidence.

## Sources
- notes/items/arxiv-org-abs-2610-30755.md: section 5; coverage judged by an LLM on MemoryAgentBench, by deterministic checks on MEME

## History
- 2026-11-16 b64: created from the RAW-RAG paper
