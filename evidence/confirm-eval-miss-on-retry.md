---
name: Confirm an eval miss by rerunning only the failing examples
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Rerun only the failing example IDs once and call a regression only when the same evaluator verdict misses on both attempts. Past a retry cap (15 examples), gate on the first attempt alone, treating the failure as structural.

## Sources
- sources/repos/Arize-ai__phoenix.md: evals/pxi/README.md and gate.py, the two-attempt CI flow (unmeasured)

## History
- 2026-11-17 b88: created from the Phoenix repo
