---
name: Retrieved memory trades accuracy for cost
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence-}
  - {to: memory-must-beat-raw-history, as: evidence+}
aliases: [memory vs full context]
---
When history fits in the window, sending all of it is usually more accurate than retrieval memory, except for pinpoint lookups where retrieval can win. Memory's main gain is cost and latency.

## Sources
- notes/items/arxiv-org-abs-2504-19413.md: Mem0 keeps most of full-context accuracy at about 7% of the tokens; full context still wins every accuracy column
- notes/items/arxiv-org-abs-2507-05257.md: MemoryAgentBench finds RAG best at accurate retrieval, long context best at test-time learning and long-range understanding
- notes/items/arxiv-org-abs-2603-23231.md: PERMA: no memory system beats full context on preference tasks; their gain is tokens
- notes/items/arxiv-org-abs-2605-27141.md: VitaBench 2.0 full-context backend (truncated at 102k) beats rewrite and RAG memory for most strong models
- notes/items/arxiv-org-abs-2606-30306.md: always-on survey cites naive recent history beating several purpose-built memory systems (no effect sizes given)
- conflicts with: rag-ties-full-context
- notes/items/arxiv-org-abs-2610-30755.md: full context beat all 12 memory systems and raw retrieval on MEME with one reader, by about 20 points
- notes/items/arxiv-org-abs-2610-07261.md: NP-Bench: routing one fact into a long context did not improve accuracy at 10k-280k tokens, it only saved cost and window space
- notes/items/gh-hust-ai-hyz-memoryagentbench.md: the repo study restates the paper: RAG wins plain retrieval, long context wins test-time learning and whole-document understanding
- sources/repos/basicmachines-co__basic-memory.md: full context scored 0.799 against 0.755 with retrieval on a small haystack, but 0.217 against 0.583 when the corpus exceeded the answerer's working window

## History
- 2026-11-15 b1: created from Mem0
- 2026-11-15 b1: corrected with MemoryAgentBench; "more accurate than any retrieval memory" was too strong, retrieval wins pinpoint lookup
- 2026-11-15 b2: refined with PERMA; statement unchanged; a third benchmark where full context wins accuracy
- 2026-11-15 b3: refined with VitaBench 2.0; statement unchanged; a fourth benchmark, with model-dependent exceptions
- 2026-11-15 b3: refined with the always-on agents survey; statement unchanged; secondhand, unquantified support
- 2026-11-16 s2: moved from concepts/ to evidence/ as a finding attached to keep-loaded-context-small (hub review v2, signed off); hub links and concept relations dropped
- 2026-11-16 b11: conflicts-with line added for rag-ties-full-context (MemDelta)
- 2026-11-16 b64: Sources line from the RAW-RAG paper note
- 2026-11-17 b72: Sources line from NP-Bench
- 2026-11-17 b81: Sources line from the MemoryAgentBench repo; statement unchanged
- 2026-11-17 b116: Sources line from the Basic Memory repo note; statement unchanged
- 2026-11-19 b168: attached to memory-must-beat-raw-history as evidence+ (promotion pass): while history fits, full context wins on accuracy and memory's gain is cost; kept on keep-loaded-context-small
