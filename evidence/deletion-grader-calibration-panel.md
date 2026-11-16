---
name: Calibrate a deletion grader on golden, destructive, alternate and insufficient outputs
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Pair each deletion case with a nearby preservation counterexample, and calibrate the grader on golden, destructive-mutant, alternate-valid and insufficient outputs before trusting its scores.

## Sources
- notes/items/gh-mrzoyo-deslop-gpt.md: evals/dev-v2-focused/grade_focused.py; gates run in order: hidden behaviour contract, remaining suite passes with a count above zero, reduction target, no additions

## History
- 2026-11-16 b37: created from deslop
