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
- notes/items/gh-fallow-rs-fallow.md: fallow audit reruns the analysis on the base ref in a temporary worktree and gates only on findings whose key is absent there, with no baseline file; matched complexity findings also compare metric values
- notes/items/gh-kucherenko-jscpd.md: jscpd builds its clone baseline from the base ref in a temporary worktree and fails past N new clones, since whole-tree thresholds fail on old clones and get switched off
- sources/repos/smixs__code-quality.md: README.md ratchet

## History
- 2026-11-16 b38: created from aislop
- 2026-11-16 f-b47: Sources line from the harness-eval study (verifier b47, log 6949: logged but never written)
- 2026-11-16 b57: Sources line from fallow
- 2026-11-16 b57: Sources line from jscpd
- 2026-11-18 b156: Sources line from the code-quality repo study
