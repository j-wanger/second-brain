---
name: Gate on the set of new findings, not a score
kind: technique
attached_to:
  - {to: no-weighted-composite-score, as: technique}
---
Gate a change on which findings are new against the baseline, not on an aggregate quality score. A score hides which finding is new, and misleads when a scan of touched files is compared with a whole-project baseline (inferred).

## Sources
- notes/items/gh-scanaislop-aislop.md: the stop gate compares a scoped score with a whole-project baseline score; inferred from reading
- notes/items/gh-redhat-community-ai-tools-harness-eval.md: findings keyed by rule, root-relative file and message hash; only findings new against the base checkout decide PASS/FAIL/REVIEW_REQUIRED

## History
- 2026-11-16 b38: created from aislop
- 2026-11-16 f-b47: Sources line from the harness-eval study (verifier b47, log 6949: logged but never written)
