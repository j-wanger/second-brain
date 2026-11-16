---
name: Hand-audit a sample of an automatic matcher's labels
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
When results are matched to ground truth by fuzzy string similarity, hand-check a sample of 100 matches per tool and report the share correct (97% here) before trusting the scores.

## Sources
- notes/items/arxiv-org-abs-2307-00714.md: Jaro-Winkler and Gestalt-ratio matching, audited by hand per tool

## History
- 2026-11-16 b12: created from the secret-detection tools study
