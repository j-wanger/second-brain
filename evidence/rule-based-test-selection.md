---
name: "Pick tests by rule, each naming what it guards"
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
aliases: [floor tests, contract-witness tests]
---
Applied to test selection: run a fixed floor of tests, plus changed tests, plus direct importers of changed code. Each floor test names the contract it witnesses, so a gap is visible.

## Sources
- notes/items/arxiv-org-abs-2608-08311.md: Ouroboros selects floor tests plus changed tests plus direct importers, with author widening; each floor test names its contract
- notes/items/arxiv-org-abs-2611-06950.md: the note infers that tests building paths in pieces and repo-wide tests have no import edge to a change, so the impact set needs a fixed always-run list, not a finer graph

## History
- 2026-11-15 b3: created from Ouroboros as a child of deterministic-baseline-first
- 2026-11-16 s2: moved from concepts/ to evidence/ as a technique attached to deterministic-baseline-first (hub review v2, signed off); hub links and concept relations dropped
- 2026-11-17 b82: Sources line from the KG-AST budgeted CI and review paper (the note's inference)
