---
name: A harness change counts as effective only against a comparable window
kind: technique
attached_to:
  - {to: compare-like-windows, as: technique}
---
Record each harness change with baseline, primary metric, guardrail metric, a comparison window flagged comparable, unverified or not-comparable, and a stop-or-revert condition. Count it effective only with comparable before and after windows.

## Sources
- notes/items/gh-qoderai-better-harness.md: intervention-ledger.mjs; same-window repair proves repair state, not effectiveness; unmeasured
- sources/repos/QoderAI__better-harness.md: models/agent-work-loop.md; scores change only when a comparable later task episode shows the repaired mechanism was routed, applied and improved the result; unmeasured

## History
- 2026-11-16 b47: created from the Better Harness study
- 2026-11-16 f-b47: moved from ablation-ladder to the new idea compare-like-windows (verifier b47)
- 2026-11-17 b103: Sources line from the better-harness repo study
