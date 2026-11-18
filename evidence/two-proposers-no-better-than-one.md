---
name: Two proposer workers did not beat one at equal proposals
kind: finding
attached_to:
  - {to: fan-out-only-for-separable-work, as: evidence+}
---
At 20 proposals on circle packing, two proposer workers of 10 each did not beat one worker of 20: radius sums 2.3729279721 against 2.4480910215, with 9 and 8 of 20 proposals timing out.

## Sources
- sources/repos/proteus-evolve__Proteus.md: CORAL-style recipe; single seed; confirmation reran the same public task, no held-out generalization; chat workers, not persistent coding agents

## History
- 2026-11-18 b150: created from the Proteus repo study
