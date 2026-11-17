---
name: Add one irrelevant item and measure the damage
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
aliases: [prompt poisoning probe, distractor tolerance]
---
The added ingredient is one unrelated record in an otherwise fixed prompt; the change in outcome shows how much stray context hurts.

## Sources
- notes/items/arxiv-org-abs-2507-00014.md: SWE-Bench-CL prepends one unrelated issue-and-patch pair and measures solution drift
- notes/items/arxiv-org-abs-2609-23570.md: a fixed passage of everyday text injected through the memory slot cost 0.7 to 3.4 points
- notes/items/cognition-com-blog-swe-grep.md: the note proposes a variant adding irrelevant but plausible files at start, counting held-out passes lost (not run)

## History
- 2026-11-15 b1: created from SWE-Bench-CL
- 2026-11-15 b2: overlaps added to sibling probes exposure-checkpoints and paired-noisy-variant
- 2026-11-15 s1: placed under ablation-ladder (a one-rung ladder with a noise ingredient); statement cut to what it adds; project content moved to consumption layer
- 2026-11-16 s2: moved from concepts/ to evidence/ as a technique attached to ablation-ladder (hub review v2, signed off); hub links and concept relations dropped
- 2026-11-16 b18: Sources line from VibeMemBench; statement unchanged
- 2026-11-17 b81: Sources line from Cognition's SWE-grep post; statement unchanged
