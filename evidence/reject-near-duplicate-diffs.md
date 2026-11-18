---
name: Reject a candidate whose diff repeats a recent accepted one
kind: technique
attached_to:
  - {to: regularize-search-moves, as: technique}
---
Compare each candidate's diff with the last 8 accepted diffs and reject it when the closest is at least 0.98 similar; an empty diff counts as a duplicate.

## Sources
- sources/repos/simple-agent-lab__RSIHub.md: library/novelty/diff_similarity.py, difflib ratio, history_k and threshold configurable (unmeasured)

## History
- 2026-11-18 b155: created from the RSIHub repo study
