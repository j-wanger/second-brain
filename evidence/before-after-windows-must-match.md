---
name: A harness change counts as effective only against a comparable window
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Record each harness change with baseline, primary metric, guardrail metric, a comparison window flagged comparable, unverified or not-comparable, and a stop-or-revert condition. Count it effective only with comparable before and after windows.

## Sources
- notes/items/gh-qoderai-better-harness.md: intervention-ledger.mjs; same-window repair proves repair state, not effectiveness; unmeasured

## History
- 2026-11-16 b47: created from the Better Harness study
