---
name: Withhold the headline when any paired arm is missing
aliases: [blocked pairs, missing is not zero]
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Report pairs only: block a pair if either arm is missing or has more than one score, withhold the headline lift if any pair is blocked, keep missing telemetry unavailable, not zero. Flag no-lift, negative delta, saturation and flakiness.

## Sources
- notes/items/gh-earendil-works-pi.md: pi evals src/report.ts
- sources/repos/earendil-works__pi.md: packages/evals report.ts and README; arm order alternates by run number

## History
- 2026-11-16 b7: created from pi
- 2026-11-17 b122: Sources line from the pi repo note
