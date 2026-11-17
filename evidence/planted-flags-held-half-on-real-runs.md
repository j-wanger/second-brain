---
name: Only about half of one rule's flags held up on real runs
kind: finding
attached_to:
  - {to: planted-ground-truth, as: evidence-}
---
A success-over-failure rule with no false alarms on planted controls saw only 8 of 15 of its flags hold up when hand-checked on real benchmark runs.

## Sources
- notes/items/gh-azimuth-labs-git-agent-trace-integrity.md: small hand-checked sample
- sources/repos/Azimuth-Labs-Git__agent-trace-integrity.md: results/README.md hand-check; most misses were tests that never started or failures already there; single rater, not blind

## History
- 2026-11-16 b44: created from agent-trace-integrity; planted controls overstated the rule's precision on real traces
- 2026-11-17 b89: Sources line from the repo note
