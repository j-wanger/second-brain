---
name: Surrogate plus uncertainty sampling cut eval labels by more than half
kind: finding
attached_to:
  - {to: surrogate-scores-cut-eval-labels, as: evidence+}
---
Median labels to reach interval width 0.05 fell from 6,889 to 3,156 on SST-2, 8,144 to 3,242 on MMLU and 15,336 to 5,840 on AG News (54-62% fewer). The surrogate alone gave 10-23% of the saving; uncertainty sampling the rest.

## Sources
- notes/items/icml-cc-virtual-2026-80000.md: 50 runs, alpha 0.05, against a plain betting e-process with uniform sampling; pools of 68k-128k items; workshop poster

## History
- 2026-11-17 b78: created from CELEUS
