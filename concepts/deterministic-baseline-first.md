---
name: Deterministic first: code before model judgment
aliases: [rule before LM, deterministic first]
kind: principle
parent: null
hubs:
  - {hub: agent-memory, edge: used_for, part: "building and guarding memory", conditions: "rule version may lose on harder, more varied tasks", evidence: "AWM rule induction 35.6 vs LM 35.5 on WebArena, but 2.0 vs 4.8 on Mind2Web", cost: null}
relations: []
---
Where code can do a step, use code rather than model judgment. Build the rule-based version first and add a model call only if it beats that baseline.

## Implementations
- notes/items/arxiv-org-abs-2409-07429.md: AWM rule-based workflow induction (dedupe by action sequence) nearly tied LM induction on one benchmark
- notes/items/arxiv-org-abs-2604-14004.md: Memory Transfer Learning: plain embedding retrieval (0.630) beat LLM reranking (0.598) and LLM rewriting of memories (0.608)
- child: deterministic-memory-validator (code enforces memory limits at the write boundary)

## History
- 2026-11-15 b1: created from AWM, partial overlap with deterministic-memory-validator
- 2026-11-15 b2: refined with Memory Transfer Learning; statement unchanged; a second case where the added model step lost to the simpler one
- 2026-11-15 s1: widened from "order to try methods in" to "deterministic first" generally, so deterministic-memory-validator becomes its child; project content moved to consumption layer
