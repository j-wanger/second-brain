---
name: Score per class, not one combined number
aliases: [avoid weighted composite scores, per-competency scoring]
kind: principle
state: proposed
hubs:
  - {hub: agent-evaluation, edge: used_for, part: "choosing the headline metric", conditions: null, evidence: "SWE-Bench-CL CL-score (design argument); MemoryAgentBench: RAG wins retrieval while long context wins learning and integration, hidden by any average", cost: "a tag per case"}
  - {hub: na-na, edge: applies_to, part: "exact sign tests on discordant cells, run per planted-case class (recall, apply rule, integrate, superseded fact)", conditions: null, evidence: "proposed", cost: "a few hours"}
relations: []
---
Report a result per question or task class, not as one combined score. Weights are knobs, and an average hides a change that helps one class and hurts another.

## Implementations
- notes/items/arxiv-org-abs-2507-00014.md: SWE-Bench-CL folds accuracy, forgetting, transfer and efficiency into a weighted composite (the case to avoid)
- notes/items/arxiv-org-abs-2507-05257.md: MemoryAgentBench scores four competencies separately so lookup strength cannot hide update weakness

## History
- 2026-11-15 b1: created from SWE-Bench-CL
- 2026-11-15 b1: refined with MemoryAgentBench; widened from "no weighted composites" to "score per class", since both are the same harm (aggregation hides effects)
