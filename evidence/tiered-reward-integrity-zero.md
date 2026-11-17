---
name: Tier the repair reward by how far the work got, zero for touching tests
kind: technique
attached_to:
  - {to: search-on-denser-proxy, as: technique}
---
Reward a repair rollout in tiers: most for a first-round resolve, less for a resolve after repair, a little for passing only the in-loop gate or for a valid submission, and zero for no submission or any modified test.

## Sources
- sources/repos/MSR-Orchard__execcritic.md: repair_reward.py tiers 1.5, 1.0, 0.2, 0.1, 0.0, mean-centered per group without dividing by the standard deviation; unmeasured

## History
- 2026-11-17 b98: created from the ExecCritic repo study
