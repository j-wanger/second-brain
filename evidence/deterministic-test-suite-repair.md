---
name: Repair generated test suites with ordered code steps, no model calls
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Repair each generated suite by ordered code steps: fix parsing, drop tests comparing the source or its hash, strip skip guards, remove imports that break collection, drop failing tests over bounded rounds, enforce a time limit, require one covered statement.

## Sources
- notes/items/arxiv-org-abs-2610-14808.md: Fig. 2; not ablated on its own

## History
- 2026-11-16 b56: created from Testuary
