---
name: "Phase budget, act borrows and reflect keeps a reserve"
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Give each phase of an agent episode a planned tool-call allowance; early phases get only theirs, the action phase borrows what they leave plus the burst allowance, and the final reflection phase keeps a protected reserve.

## Sources
- sources/repos/proteus-evolve__Proteus.md: proteus/core/budget.py; normal and hard limits; unmeasured

## History
- 2026-11-18 b150: created from the Proteus repo study
