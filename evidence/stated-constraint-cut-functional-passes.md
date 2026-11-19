---
name: "Fewer main-task passes with an extra rule stated, non-causally"
kind: finding
attached_to:
  - {to: remove-false-cue-before-adding-instruction, as: evidence+}
---
Across four models, functional test passes were 706 without a stated review constraint and 644 with it, one run per cell, an ablation the paper calls non-causal.

## Sources
- notes/items/arxiv-org-abs-2609-04167.md: one run per cell; the paper calls the ablation non-causal

## History
- 2026-11-16 b42: created from the review-constraint test paper
- 2026-11-16 f-b42: causal clause removed (verifier b42, log 5961): the paper calls the ablation non-causal
- 2026-11-19 b169: moved from keep-loaded-context-small to remove-false-cue-before-adding-instruction (consolidation): one added instruction cut functional passes
