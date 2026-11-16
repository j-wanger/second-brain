---
name: "Pre-check each review finding by rule before it reaches the author"
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Before a reviewer finding reaches the author, check by rule that it cites a line inside the diff, that the cited symbol still exists at the tip, and that no open issue already covers it.

## Sources
- notes/items/arxiv-org-abs-2607-03316.md: the note's design from the paper's false-positive causes; not tested

## History
- 2026-11-16 b42: created from the review-comment reply study
