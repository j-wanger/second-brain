---
name: Nearly a fifth of covered branch outcomes could flip with no test failing
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Across 11 Java projects and 51,382 branch outcomes, 18% of covered outcomes could be flipped with no test failing; assertions turned off raised that gap and lowered held-out fault detection on every project.

## Sources
- notes/items/arxiv-org-abs-2610-33708.md: Sec. 4; fault sites near activated-but-undetected outcomes were 12.4 to 54.7 points more likely to hide a surviving fault

## History
- 2026-11-16 b27: created from Veritas
