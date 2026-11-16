---
name: Build each summary from raw records, not earlier summaries
aliases: [prior store hidden from the writer, no summary of summaries]
kind: principle
parent: derived-knowledge-checkable-against-origin
hubs:
  - {hub: agent-memory, edge: used_for, part: "what the memory writer may read", conditions: "raw records must still fit the writer's context", evidence: "Memory collapse ablation (ARC, GPT-5.4, step 400): append-only with prior store visible 50.0 vs hidden 70.0", cost: "re-reading raw records"}
relations:
  - {to: append-only-memory, type: supports, why: "both stop a writer from compounding its own drift"}
  - {to: knowledge-moves-between-layers, type: supports, why: "folding without a link back to detail loses it"}
---
A writer building new notes reads the raw records, not its own earlier summaries; summarising summaries compounds their errors.

## Implementations
- notes/items/arxiv-org-abs-2605-12978.md: memory-collapse study: letting old abstractions condition new ones cut the score 20 points against a writer that saw only raw trajectories

## History
- 2026-11-15 b2: created from the memory-collapse study as a child of derived-knowledge-checkable-against-origin
