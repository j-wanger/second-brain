---
name: Test model plumbing on recorded fixtures, not live calls
aliases: [no test spawns a model]
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Tests never call a model: record a few real outputs as fixtures and derive stall, truncation and rate-limit cases by patching them.

## Sources
- notes/items/gh-umputun-revmux.md: revmux has four recorded fixtures

## History
- 2026-11-16 b8: created from revmux
