---
name: Seven harness setups on one model could not be told apart on pass rate
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
  - {to: cost-beside-accuracy, as: evidence+}
---
With the model fixed, seven harness setups over 560 trials passed 71.3% to 78.8%, every interval 32 to 39 points wide; one harness cost $0.44 per solved task against $0.19 to $0.24, mostly cache writes.

## Sources
- sources/repos/garrytan__g-harness-evals.md: findings/harness-cost; dev, 20 public tasks, 14 of 20 saturated so gaps under 7.7 to 14.2 points could hide; cost gap descriptive; author discloses ties to harnesses tested

## History
- 2026-11-17 b126: created from the g-harness-evals repo study
