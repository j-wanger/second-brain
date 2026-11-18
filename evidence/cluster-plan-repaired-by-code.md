---
name: Code repairs a model's work plan so it cannot change what is judged
kind: technique
attached_to:
  - {to: batch-judgments-by-shared-evidence, as: technique}
---
Code repairs a model planner's criterion clusters (drops unknown ids, keeps the first duplicate, splits oversize clusters, adds missing ids as singletons) and falls back to singletons, so a bad plan loses savings but cannot change what is judged.

## Sources
- sources/repos/rsanayei__Sauron.md: docs/architecture.md; unmeasured

## History
- 2026-11-18 b153: created from the Sauron repo study
