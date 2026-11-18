---
name: Among arms within noise of the best, deploy the simplest
kind: technique
attached_to:
  - {to: regularize-search-moves, as: technique}
---
Deploy the prompt arm with the best validation score, but among arms within the noise band of the best (0.007) pick the simplest, in a declared order: zero-shot, then manual, then searched. It costs no extra rollouts.

## Sources
- sources/repos/lanshi17__APC.md: scripts/auto_apc_gate.py (unmeasured)

## History
- 2026-11-18 b138: created from the APC repo study; cost-aware-admissibility admits only cheaper changes inside the band, this one orders arms by simplicity at deploy time
