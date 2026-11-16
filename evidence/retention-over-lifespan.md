---
name: Check each fact stays stored for as long as it is needed
kind: technique
attached_to:
  - {to: evaluate-memory-over-time, as: technique}
aliases: [memory retention rate, required lifespan]
---
The planted facts each have a span in which they are needed. Check the store itself at points inside that span: a fact evicted before its span ends is a failure even if no question hit it.

## Sources
- notes/items/arxiv-org-abs-2605-25535.md: PerMemBench Memory Retention Rate samples 20 checkpoints per fact; presence is judged by an LLM over the top-10 similar entries

## History
- 2026-11-15 b3: created from PerMemBench as a child of planted-ground-truth
- 2026-11-16 s2: moved from concepts/ to evidence/ as a technique attached to evaluate-memory-over-time (hub review v2, signed off); hub links and concept relations dropped
