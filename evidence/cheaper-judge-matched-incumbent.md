---
name: A smaller match judge agreed with the larger one it replaced
kind: finding
attached_to:
  - {to: judge-criteria-over-judge-model, as: evidence+}
---
A smaller eval match judge agreed with the incumbent larger judge on 98.8% of 254 pairs (kappa 0.93), moved per-PR recall by 0.3 points and ran 1.6 times faster. Agreement was measured against the incumbent, not human labels.

## Sources
- sources/repos/kodustech__kodus-ai.md: evals/investigation/agreement/README.md; 8 PRs; the incumbent matched only 23 of 254 pairs

## History
- 2026-11-18 b136: created from the kodus-ai repo study
