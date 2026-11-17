---
name: Agents thrashed on the right file or overwrote a near-correct edit
kind: finding
attached_to:
  - {to: score-final-state, as: evidence+}
---
Of 914 edit-quality failures, 29.1% were thrashing (several edits on the right file, none in the final diff) and 10.6% overwrote an intermediate edit that matched the reference well; thrashing grew with trajectory length.

## Sources
- notes/items/arxiv-org-abs-2603-24631.md: A.18 and A.23; sub-type thresholds are hand-set

## History
- 2026-11-16 b54: created from TRAJEVAL
