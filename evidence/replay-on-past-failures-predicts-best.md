---
name: Replaying a cut on past failures predicted its loss best, still weakly
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Proxies predicted a cut's missed failures poorly: size reduction R² 0.45 at best, test-requirement loss 0.25. Replaying the cut on the first half of later failures predicted the second half best, R² 0.57, Kendall τb 0.64.

## Sources
- notes/items/doi-org-10-1145-3213846-3213875.md: sections 5.2 and 5.3; the missed-failure rate did not trend with distance from the reduction point, so a cut needs re-measuring on new failures

## History
- 2026-11-16 b11: created from the test-suite reduction study
