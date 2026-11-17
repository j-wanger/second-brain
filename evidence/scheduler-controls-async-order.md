---
name: Let the test control promise resolution order
kind: technique
attached_to:
  - {to: reproduce-flake-before-fixing, as: technique}
---
Give the test a scheduler that controls the order in which pending promises resolve, so an async race becomes reproducible instead of depending on timing.

## Sources
- notes/items/gh-dubzzz-fast-check.md: fc.scheduler() in SchedulerArbitrary.ts

## History
- 2026-11-16 b57: created from fast-check
