---
name: Report results per band of a model-free task difficulty score
kind: technique
attached_to:
  - {to: no-weighted-composite-score, as: technique}
---
Give each eval task a deterministic, model-free difficulty score from static features of its fix and repository, such as lines changed, hunk count and hunk spread, and report results per difficulty band.

## Sources
- notes/items/arxiv-org-abs-2608-18280.md: the authors' aim; needs the gold patch, so it fits grading and benchmark design, not run-time routing

## History
- 2026-11-17 b79: created from the issue-resolution difficulty paper
