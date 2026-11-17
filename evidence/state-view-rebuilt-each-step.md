---
name: Rebuild a short state view each step, marking what is still current
kind: technique
attached_to:
  - {to: propagate-invalidation, as: technique}
---
Each step, rebuild a short view at the end of the model input: a task anchor, recently modified files, and observed ranges marked current, possibly stale or no claim. Drop old views so the cached prefix survives.

## Sources
- notes/items/arxiv-org-abs-2608-00808.md: section Runtime State View; built by code from read, edit and command records, no model calls

## History
- 2026-11-16 b54: created from Ledger
