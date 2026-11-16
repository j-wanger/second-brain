---
name: Replay a gate's decisions on labelled scenarios in CI
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Label scenarios of gate calls as expected, must-deny, redundant or with relevant questions, and replay them deterministically in CI, comparing the working tree with older refs on denials, bypasses and token cost.

## Sources
- notes/items/gh-affaan-m-ecc.md: 20 labelled scenarios, 184 hook calls

## History
- 2026-11-16 b20: created from ECC's GateGuard evaluation
