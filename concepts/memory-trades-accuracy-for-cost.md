---
name: Retrieved memory trades accuracy for cost
aliases: [memory vs full context]
kind: tradeoff
parent: null
hubs:
  - {hub: agent-memory, edge: used_for, part: "whether to build a memory layer at all", conditions: "history fits the window; depends on the task class", evidence: "Mem0 on LoCoMo (~26k, LLM judge): full context 72.9% vs best memory 68.4%; MemoryAgentBench: RAG wins pinpoint retrieval, long context wins learning and integration; PERMA: full-context reasoning models 0.88/0.955 MCQ vs best memory system 0.81/0.73 at ~700 tokens (10 users); VitaBench 2.0: full context 0.503 vs LLM-rewritten profile 0.454 vs RAG 0.430 (Claude-Opus-4.6), two models slightly better with rewrite", cost: null}
  - {hub: agent-cost-latency, edge: used_for, part: "tokens and latency per turn", conditions: null, evidence: "Mem0 p95 latency 17.1s vs 1.44s, ~7% of tokens", cost: null}
relations:
  - {to: long-context-degrades, type: contrasts, why: "long context loses accuracy, yet at moderate lengths it still beats retrieval except on pinpoint lookup"}
  - {to: no-weighted-composite-score, type: supports, why: "which side wins depends on the task class"}
---
When history fits in the window, sending all of it is usually more accurate than retrieval memory, except for pinpoint lookups where retrieval can win. Memory's main gain is cost and latency.

## Implementations
- notes/items/arxiv-org-abs-2504-19413.md: Mem0 keeps most of full-context accuracy at about 7% of the tokens; full context still wins every accuracy column
- notes/items/arxiv-org-abs-2507-05257.md: MemoryAgentBench finds RAG best at accurate retrieval, long context best at test-time learning and long-range understanding
- notes/items/arxiv-org-abs-2603-23231.md: PERMA: no memory system beats full context on preference tasks; their gain is tokens
- notes/items/arxiv-org-abs-2605-27141.md: VitaBench 2.0 full-context backend (truncated at 102k) beats rewrite and RAG memory for most strong models
- notes/items/arxiv-org-abs-2606-30306.md: always-on survey cites naive recent history beating several purpose-built memory systems (no effect sizes given)

## History
- 2026-11-15 b1: created from Mem0
- 2026-11-15 b1: corrected with MemoryAgentBench; "more accurate than any retrieval memory" was too strong, retrieval wins pinpoint lookup
- 2026-11-15 b2: refined with PERMA; statement unchanged; a third benchmark where full context wins accuracy
- 2026-11-15 b3: refined with VitaBench 2.0; statement unchanged; a fourth benchmark, with model-dependent exceptions
- 2026-11-15 b3: refined with the always-on agents survey; statement unchanged; secondhand, unquantified support
