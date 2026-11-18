---
name: Group duplicate review findings before judging, and share matches among them
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Before judging, have a model group duplicate review findings, those describing one problem that a single change would fix, keeping them separate when in doubt; a judge match then counts for every sibling, so duplicates are not false positives.

## Sources
- sources/repos/withmartian__code-review-benchmark.md: offline/code_review_benchmark/step2_5_dedup_candidates.py, step3_judge_comments.py; unmeasured

## History
- 2026-11-18 b163: created from a second code-review-benchmark (withmartian) repo study; dedup before judging so repeats are not false positives
