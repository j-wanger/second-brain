---
name: Retrieval tied full context once one factor changed at a time
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
  - {to: memory-must-beat-raw-history, as: evidence-}
---
GPT-4o-mini on LongMemEval-S: MiniLM RAG 47.2% against full context 49.8% (p=0.34); a cloud embedder lifted RAG to 53.4% (p=0.004). Random chunks of the same budget scored 3.2%, near no memory at 2.2%.

## Sources
- notes/items/arxiv-org-abs-2606-29914.md: MemDelta Table 3; one run per cell, paired McNemar tests; synthetic chat recall, not coding work
- conflicts with: memory-trades-accuracy-for-cost

## History
- 2026-11-16 b11: created from MemDelta
- 2026-11-19 b168: attached to memory-must-beat-raw-history as evidence- (promotion pass): retrieval tied full context and with a better embedder beat it, so raw history does not always match or beat memory
