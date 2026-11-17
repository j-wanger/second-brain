---
name: Higher mean success came with fewer tasks passing every trial
kind: finding
attached_to:
  - {to: report-repeat-success, as: evidence+}
---
On OSBench, mechanism feedback beat summary feedback on mean strict success, 32.87% vs 29.40%, yet fewer tasks passed all three trials, 25.00% vs 26.39%.

## Sources
- sources/repos/HuangShengZeBlueSky__dsh-harness-evolution.md: docs/METHODS.md; one adaptive search per arm, three test trials of one artifact; mechanism trailed summary on ALFWorld (94.50% vs 95.41%)

## History
- 2026-11-17 b95: created from the dsh-harness-evolution repo study
