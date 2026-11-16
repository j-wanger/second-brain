---
name: Check always-loaded context against a fixed token budget
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Sum the estimated tokens of every context file loaded on each turn and report when the total passes a fixed budget, by default 4,000.

## Sources
- notes/items/gh-yawlabs-ctxlint.md: checks/tier-tokens.ts, a chars/4 estimate

## History
- 2026-11-16 b39: created from ctxlint
