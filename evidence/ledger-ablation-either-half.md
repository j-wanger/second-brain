---
name: On one model either half of the state layer got nearly all the gain; on another the mediator carried it
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
---
For one model, the state view alone resolved 320, the action mediator alone 321, both 321, against 281; for another, 385, 402 and 405 against 379. The state view drove the token cut.

## Sources
- notes/items/arxiv-org-abs-2608-00808.md: ablation; same single-run design

## History
- 2026-11-16 b54: created from Ledger
- 2026-11-16 f-b54: renamed (verifier b54, log 8122): for the second model the state view alone added 6 of the 26 tasks
