---
name: Retrieved memory trades accuracy for cost
aliases: [memory vs full context]
kind: tradeoff
state: proposed
hubs:
  - {hub: agent-memory, edge: used_for, part: "whether to build a memory layer at all", conditions: "history fits the window; depends on the task class", evidence: "Mem0 on LoCoMo (~26k, LLM judge): full context 72.9% vs best memory 68.4%; MemoryAgentBench: RAG wins pinpoint retrieval, long context wins learning and integration", cost: null}
  - {hub: agent-cost-latency, edge: used_for, part: "tokens and latency per turn", conditions: null, evidence: "Mem0 p95 latency 17.1s vs 1.44s, ~7% of tokens", cost: null}
relations:
  - {to: long-context-degrades, type: contrasts, why: "long context loses accuracy, yet at moderate lengths it still beats retrieval except on pinpoint lookup"}
  - {to: no-weighted-composite-score, type: supports, why: "which side wins depends on the task class"}
---
When history fits in the window, sending all of it is usually more accurate than retrieval memory, except for pinpoint lookups where retrieval can win. Memory's main gain is cost and latency.

## Implementations
- notes/items/arxiv-org-abs-2504-19413.md: Mem0 keeps most of full-context accuracy at about 7% of the tokens; full context still wins every accuracy column
- notes/items/arxiv-org-abs-2507-05257.md: MemoryAgentBench finds RAG best at accurate retrieval, long context best at test-time learning and long-range understanding

## History
- 2026-11-15 b1: created from Mem0
- 2026-11-15 b1: corrected with MemoryAgentBench; "more accurate than any retrieval memory" was too strong, retrieval wins pinpoint lookup
