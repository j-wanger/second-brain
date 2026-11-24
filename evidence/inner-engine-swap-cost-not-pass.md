---
name: Swapping a harness's inner engine raised cost with no detectable pass change
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
Swapping one harness's inner engine left pass inconclusive (66 vs 63 of 80, p 0.688, below a 14.5-point detectable difference) while median cost per trial rose from $0.0033 to $0.0083; the new engine's delegation tool went unused in 100 trials.

## Sources
- sources/repos/garrytan__g-harness-evals.md: CHANGELOG; 200 trials, 2 cells, preregistered minimum detectable difference; dev-era run, model not named in the entry

## History
- 2026-11-23 b179: created from g-harness-evals note item 35 (measurement lens)
