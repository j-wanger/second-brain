---
name: Screen a tester's tests before the builder sees them
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Before showing a tester agent's tests to the builder, run a deterministic smell check, such as an assertion inside a setup hook or a conditional that skips the check, so a defective test does not steer the builder.

## Sources
- notes/items/gh-jhonatanmizu-snuts-js.md: the note's proposal from SNUTS.js's detectors; not run

## History
- 2026-11-17 b70: created from SNUTS.js
