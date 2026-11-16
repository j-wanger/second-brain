---
name: Freezing each accepted stage recovered what a final check could not
kind: finding
attached_to:
  - {to: fork-state-per-stage, as: evidence+}
  - {to: feedback-names-the-failure, as: evidence-}
---
On four chained stages, one final check with 12 retries recovered 0 of 150 runs, and naming the failing stage also recovered 0 of 150; accepting and freezing each stage recovered 73 of 150.

## Sources
- notes/items/gh-veriker-admit-only-what-rederives.md: toy tasks, mostly one small model

## History
- 2026-11-16 b15: created from veriker admit-only-what-rederives
