---
name: Gate on the paired per-task delta beyond k standard errors, on validation only
kind: technique
attached_to:
  - {to: regularize-search-moves, as: technique}
---
Accept a candidate only when its mean per-task delta on the validation split exceeds k times that delta's standard error; refuse to gate on train, and floor the standard error so cross-task spread cannot understate trial noise.

## Sources
- notes/items/gh-skillberry-ai-cap-evolve.md: core/cap_evolve/gate.py paired mode and paired_se_floor; shared by all five search algorithms so the gate cannot be forked; unmeasured

## History
- 2026-11-16 b23: created from cap-evolve
