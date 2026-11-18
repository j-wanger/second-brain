---
name: Score summary retention by verbatim atoms against a regex baseline
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Score a summary's retention with no model judge: recall is the share of hindsight-verified literal atoms (paths, SHAs, PR numbers, errors, URLs) that appear verbatim in it, compared against a regex-only extraction of the same history.

## Sources
- sources/repos/cai-jianfeng__compact-bench.md: harness/e2_score.py and cb_common.py anchor_baseline; the repo reports no result numbers

## History
- 2026-11-17 b117: created from the compact-bench repo
