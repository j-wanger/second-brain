---
name: Ship reorder-only first and record what selection would save
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Before trusting test deselection, ship a mode that only reorders tests, affected and fastest first, skipping nothing, and record per run the tests and seconds selection would have saved.

## Sources
- notes/items/gh-tarpas-pytest-testmon.md: --testmon-noselect and the per-run saved-time record

## History
- 2026-11-16 b38: created from pytest-testmon
