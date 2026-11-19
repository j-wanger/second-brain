---
name: A patch-clone judge agreed with a human at kappa 0.81, humans at 0.92
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
  - {to: measure-labeller-agreement, as: evidence+}
---
On 50 patch pairs, a model classifying clone type agreed with a human annotator at kappa 0.81 (86.0%), against 0.92 between the two humans; most confusion was between near-clones and non-clones.

## Sources
- sources/repos/ARiSE-Lab__understanding-apr-agents.md: T8; the validated judge is named Claude 3.5 Sonnet while T4 says its labels came from Claude Sonnet 4, so the checked judge may not be the one used

## History
- 2026-11-17 b86: created from the study's supplementary repo; a judge measured against human labels before its results are used
- 2026-11-19 b168: attached to measure-labeller-agreement as evidence+ (promotion pass): reports agreement between the humans beside the judge's agreement with a human
