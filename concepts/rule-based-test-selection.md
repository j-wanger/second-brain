---
name: Pick tests by rule, each naming what it guards
aliases: [floor tests, contract-witness tests]
kind: pattern
parent: deterministic-baseline-first
hubs:
  - {hub: agent-verification, edge: used_for, part: "which tests gate a change", conditions: "needs an import graph", evidence: "Ouroboros test_selection design; not measured", cost: "low"}
relations: []
---
Applied to test selection: run a fixed floor of tests, plus changed tests, plus direct importers of changed code. Each floor test names the contract it witnesses, so a gap is visible.

## Implementations
- notes/items/arxiv-org-abs-2608-08311.md: Ouroboros selects floor tests plus changed tests plus direct importers, with author widening; each floor test names its contract

## History
- 2026-11-15 b3: created from Ouroboros as a child of deterministic-baseline-first
