---
name: An untouched file settles a review comment as not addressed
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Score whether a review comment was addressed deterministically first: if the reviewed file never changed after the comment, it is not addressed. Only the rest go to a model label of the later diff.

## Sources
- notes/items/arxiv-org-abs-2508-18771.md: Table VIII; the shortcut settled 65% of comments; the two-stage model label scored 91.5% against 150 human labels

## History
- 2026-11-17 b82: created from the AI code review GitHub Actions study (arXiv 2508.18771)
