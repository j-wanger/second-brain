---
name: A log reducer's gain over grep came from three of 35 cases
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
An either-or grep/tail log router beat plain grep 0.666 vs 0.639 with a 4.5x token cut, but it chose grep in 32 of 35 cases, so the gain came from three cases.

## Sources
- notes/items/arxiv-org-abs-2605-28876.md: LogDx-CI routing records checked by the note; the 120k threshold was tuned on the scored data

## History
- 2026-11-17 b84: created from LogDx-CI
