---
name: Give records short local IDs in the prompt
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
aliases: [integer ID aliasing]
---
When a model must refer to stored records, swap long IDs for small integers or letters before the prompt and map them back after. Short IDs are harder to invent.

## Sources
- notes/items/arxiv-org-abs-2504-19413.md: Mem0 replaces memory UUIDs with small integers in the extraction prompt
- notes/items/gh-mem0ai-mem0.md: the open-source v3 write path still swaps memory UUIDs for integers, labelled anti-hallucination in the code; benefit unmeasured
- sources/repos/ZJU-CTAG__ExLabel.md: rerank candidates shown as A, B, ..., AA instead of commit-SHA-like IDs and mapped back after parsing; unmeasured
- sources/repos/alibaba__open-code-review.md: grouping prompt lists files with zero-based indices and requires the model to answer by index, never path
- sources/repos/championswimmer__pi-context-prune.md: summaries name pruned calls t1, t2; the map to provider tool-call IDs sits in metadata the model never sees, and the recall tool takes the short refs

## History
- 2026-11-15 b1: created from Mem0
- 2026-11-15 s1: project content moved to consumption layer
- 2026-11-16 s2: moved from concepts/ to evidence/ as a technique attached to quote-bound-judgment (hub review v2, signed off); hub links and concept relations dropped
- 2026-11-16 b40: Sources line from the mem0 repo
- 2026-11-17 b109: Sources line from the ExLabel repo study; statement widened from small integers to small integers or letters
- 2026-11-17 b112: Sources line from the open-code-review repo study
- 2026-11-17 b118: Sources line from the pi-context-prune repo study; statement unchanged
