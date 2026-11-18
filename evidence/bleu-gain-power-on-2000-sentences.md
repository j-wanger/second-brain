---
name: A one-point BLEU gain on 2000 sentences has power about 0.76
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
In simulation, a true 1.0-point BLEU gain on a 2000-sentence test set (baseline 25.8) was detected with power 0.756 by a randomization test, with Type-M error 1.200.

## Sources
- sources/repos/dallascard__NLP-power-analysis.md: BLEU.ipynb; 500 outer trials of 1000 randomizations, assumed per-sentence effect model with 0.13 of sentences unaffected

## History
- 2026-11-17 b121: created from the NLP power-analysis repo
