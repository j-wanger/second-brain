---
name: Credit a cold cache on the first turn when comparing cost
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Since prompt caching cannot be switched off, credit each run's first-turn cache read up to the arm's median first-turn read before comparing cost, so run order does not decide it.

## Sources
- sources/repos/hyang0129__onlycodes.md: q3_unanimous_pass.py and 03_method.md (unmeasured)

## History
- 2026-11-17 b131: created from the onlycodes repo study
