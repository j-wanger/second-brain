---
name: Ship reorder-only first and record what selection would save
kind: technique
attached_to:
  - {to: validate-test-selection-against-full-suite, as: technique}
---
Before trusting test deselection, ship a mode that only reorders tests, affected and fastest first, skipping nothing, and record per run the tests and seconds selection would have saved.

## Sources
- notes/items/gh-tarpas-pytest-testmon.md: --testmon-noselect and the per-run saved-time record

## History
- 2026-11-16 b38: created from pytest-testmon
- 2026-11-19 b170: moved from cost-beside-accuracy to validate-test-selection-against-full-suite (consolidation): member of the new idea validate-test-selection-against-full-suite: measure the saving with an order-only mode before letting selection skip
