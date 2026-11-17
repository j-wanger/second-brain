---
name: Naive retrieval over raw history ranked first in six of seven settings
kind: finding
attached_to:
  - {to: raw-value-summary-key, as: evidence+}
---
Against large agentic memory systems run on the same data and readers, naive retrieval over raw history ranked first in six of seven benchmark-reader settings, by margins of 0.13 to 5.53 points.

## Sources
- notes/items/gh-litmeb-raw-rag.md: README headline; LLM-judged conversation QA; margins over the best baseline often under 1 point; an outside team reproduced LoCoMo within 0.4 points
- notes/items/arxiv-org-abs-2610-30755.md: the paper: margins 0.13-0.95 points on LoCoMo and LongMemEval, 4.5-5.5 on MemoryAgentBench; most wins under one point
- sources/repos/Litmeb__RAW-RAG.md: repo README again: first in six of seven, lost on MEME with DeepSeek-V4-Flash (43.19 vs 44.71); an outside LoCoMo reproduction got 88.68 vs 89.07 and 93.48 vs 93.70

## History
- 2026-11-16 b60: created from the RAW-RAG repo study
- 2026-11-16 b64: Sources line from the RAW-RAG paper note
- 2026-11-17 b98: Sources line from a second RAW-RAG repo study
