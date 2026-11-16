---
name: Try the deterministic version before the model
aliases: [rule before LM]
kind: principle
state: proposed
hubs:
  - {hub: na-na, edge: applies_to, part: "dedupe mutant-killing test patterns before an LM summarizer", conditions: null, evidence: "inferred from AWM", cost: "low"}
  - {hub: agent-memory, edge: used_for, part: "building memory from runs", conditions: "rule version may lose on harder, more varied tasks", evidence: "AWM rule induction 35.6 vs LM 35.5 on WebArena, but 2.0 vs 4.8 on Mind2Web", cost: null}
relations:
  - {to: deterministic-memory-validator, type: overlaps, why: "shared: prefer code over model judgment; differs: this is the order to try methods in, that one enforces limits at a boundary"}
---
Before adding a model call to a step, build a rule-based version and keep the model only if it beats that baseline.

## Implementations
- notes/items/arxiv-org-abs-2409-07429.md: AWM rule-based workflow induction (dedupe by action sequence) nearly tied LM induction on one benchmark

## History
- 2026-11-15 b1: created from AWM, partial overlap with deterministic-memory-validator
