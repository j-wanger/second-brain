---
name: Record a reason and the RNG state for every selection decision
kind: technique
attached_to:
  - {to: search-from-an-archive, as: technique}
---
A parent-selection policy gives a reason for every eligible candidate, and each decision is stored with its RNG state before and after, so a search's draws can be replayed and audited.

## Sources
- notes/items/gh-proteus-evolve-proteus.md: Proteus's selection policies (ScalarBest, UniformParent, KeepAll, ParetoFront); unmeasured

## History
- 2026-11-16 b23: created from Proteus
