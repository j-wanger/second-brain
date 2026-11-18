---
name: A keyword baseline scored over half on some memory benchmarks
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
An IDF-weighted keyword baseline scored over 50% on some memory benchmarks, so a memory system's loss to raw retrieval shows most where plain retrieval already works.

## Sources
- notes/items/arxiv-org-abs-2610-34073.md: Sec. 4.5
- sources/repos/hexuan21__MemoryTax.md: project page: an IDF-keyword matcher over the two rarest query words passes 50% on some benchmarks, RAG-Hybrid about 70%; Qwen3.6-27B

## History
- 2026-11-16 b40: created from Memory Tax
- 2026-11-17 b131: Sources line from the Memory Tax repo study
