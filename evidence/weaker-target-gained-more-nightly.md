---
name: A weaker target gained more from nightly skill learning
kind: finding
attached_to:
  - {to: self-improvement-gain-tracks-base-model, as: evidence-}
  - {to: self-improvement-gain-tracks-base-model, as: evidence+}
---
In nightly skill learning on one benchmark, a weaker target gained +11.9 points against +6.0 for a stronger one, with 44 against 20 points of headroom; one seed, and a seed check on the weak target spread −1.9 to +4.7.

## Sources
- sources/repos/microsoft__SkillOpt.md: docs/sleep/RESULTS.md; the gain tracked headroom, not model strength; recalling 20 past tasks instead of 10 raised the stronger target's gain from +3.1 to +4.5 (single seed)

## History
- 2026-11-18 b141: created from the SkillOpt repo study
