---
name: Compare strategies paired by item within one judge
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
  - {to: compare-within-one-judge, as: technique}
---
Compare two strategies within one judge, paired by instance, with permutation tests and instance-level bootstrap intervals, rather than comparing absolute scores across judges.

## Sources
- notes/items/arxiv-org-abs-2611-02566.md: 1,000 instance-level bootstrap resamples; strict and lenient judge prompts as a sensitivity check

## History
- 2026-11-16 b43: created from CR-Bench-v2
- 2026-11-19 b169: also attached to compare-within-one-judge (consolidation), kept on small-gaps-need-intervals: member of the new idea compare-within-one-judge
