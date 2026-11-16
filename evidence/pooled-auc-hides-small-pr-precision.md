---
name: A high pooled AUC hid near-zero precision on small pull requests
kind: finding
attached_to:
  - {to: no-weighted-composite-score, as: evidence+}
---
Reviewing the top 20% of predicted agent pull requests caught 69% of high-cost ones, and within size quartiles AUC was 0.82-0.96, but precision at 20% in the smallest quartile was 0.035.

## Sources
- notes/items/arxiv-org-abs-2601-00753.md: Tables 4 and 5; the 69% uses a model including commit count, which grows with review rounds (inferred)

## History
- 2026-11-16 b41: created from the agent PR review-effort paper
