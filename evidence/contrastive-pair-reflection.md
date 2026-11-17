---
name: Derive a rule by contrasting a better and a worse run on one input
kind: technique
attached_to:
  - {to: verbal-reflection-on-failure, as: technique}
---
On inputs where runs vary most, compare a better and a worse trajectory on the same input and derive a rule. Skip when the good run is not clearly good or the bad run not clearly bad.

## Sources
- notes/items/gh-stanfordnlp-dspy.md: SIMBA's OfferFeedback; skips unless the good run is above the 10th percentile and the bad run below the 90th; unmeasured
- notes/items/gh-google-research-reasoning-bank.md: induce_scaling.py PARALLEL_SI gives several attempts at one task to the extractor and asks what the successes share and what the failures got wrong, at most 5 items; no skip rule

## History
- 2026-11-16 b23: created from DSPy
- 2026-11-16 f-b60: ReasoningBank Sources line moved here from the dropped self-contrast-lesson-extraction (verifier b60, log 9211)
