---
name: Small Likert differences stay underpowered even with many items
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
In simulated high-variance Likert evaluations, a 0.05 mean difference had power 0.27 with 500 items and 3 raters (0.34 with 10); at a 0.1 difference on 50 items, raters 3 to 10 raised power from 0.44 to 0.7.

## Sources
- sources/repos/dallascard__NLP-power-analysis.md: human_eval CSV and power_sim.R; 200 simulations per cell, variances fitted to public human-eval data

## History
- 2026-11-17 b121: created from the NLP power-analysis repo
