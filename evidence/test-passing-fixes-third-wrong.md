---
name: "A third of test-passing automated fixes were rated incorrect"
kind: finding
attached_to:
  - {to: refine-to-green-overfits, as: evidence+}
---
Experts rated 131 of 195 test-passing automated repair fixes correct (67.18%): passing the failing tests did not mean a correct fix.

## Sources
- notes/items/arxiv-org-abs-2610-07289.md: three judges who did not own the code; proprietary model

## History
- 2026-11-16 b42: created from the low-latency test-repair agent paper
