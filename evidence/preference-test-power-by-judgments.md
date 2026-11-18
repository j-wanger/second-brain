---
name: A pairwise preference test needs about 100 judgments
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
In simulation, a pairwise human-preference test with true preference 0.65 had power 0.826 with 100 judgments but only 0.305 with 25.

## Sources
- sources/repos/dallascard__NLP-power-analysis.md: Figure 01 notebook; binomial simulation, 100000 trials, null preference 0.5, alpha 0.05, hypothetical effect

## History
- 2026-11-17 b121: created from the NLP power-analysis repo
