---
name: Route a finding to the human when its smallest fix grows the system
kind: technique
attached_to:
  - {to: review-checks-correctness-not-need, as: technique}
---
Classify a review finding by its remedy, not its topic: if the smallest honest fix would add state, a schema, retry machinery or a subsystem, send it to the human even when the defect looks mechanical.

## Sources
- notes/items/gh-kunchenguid-no-mistakes.md: no-mistakes review prompt, review.go

## History
- 2026-11-16 b62: created, from the no-mistakes repo
