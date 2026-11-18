---
name: A cheap pre-check skips the tester when the issue has no reproducible example
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Before running a test-writing agent, one cheap model call answers in JSON whether the issue holds a reproducible example; if not, the reproducer step is skipped.

## Sources
- notes/items/gh-autocoderoversg-auto-code-rover.md: NoReproductionStep guard in TestAgent

## History
- 2026-11-16 b53: created from the AutoCodeRover repo
