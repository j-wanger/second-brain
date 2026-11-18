---
name: An LLM audit found about half of real stale-doc drift
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
Against a 47-item key of real stale-documentation drift, one model audit run found about 50% and three pooled runs 64%, at precision 0.93 to 1.00; history-only and semantic drift were mostly missed.

## Sources
- notes/items/arxiv-org-abs-2610-32578.md: 20 planted errors added; the note's conclusion is to write a check for anything expressible as an invariant
- sources/repos/avtak__divan.md: the audit script's comment: one run found 22 to 25 of 47, two merged 27 to 29, three 30, at about $1.40 a run

## History
- 2026-11-16 b43: created from Lessons Outlive Their Failures
- 2026-11-17 b115: Sources line from the divan repo study; statement unchanged
