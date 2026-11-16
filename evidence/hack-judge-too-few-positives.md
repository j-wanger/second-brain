---
name: A hack judge's zero errors rested on 12 positives
kind: finding
attached_to:
  - {to: zero-count-bounds-the-rate, as: evidence+}
  - {to: small-gaps-need-intervals, as: evidence+}
---
Judges seeing only problem and final solution made 0 errors (two models) or 1 false positive, but with 12 true positives in 308 runs they cannot be ranked; judges failed on a wrong test they never see.

## Sources
- notes/items/arxiv-org-abs-2511-21654.md: EvilGenie Table 4 and App. E; single-file contest code, authors cite worse judge results on SWE-bench

## History
- 2026-11-16 b17: created from EvilGenie
