---
name: Tier secret rules by cost and rescan when the rules change
kind: technique
attached_to:
  - {to: propagate-invalidation, as: technique}
---
Split secret rules in two: anchored vendor formats with literal prefilters and placeholder validators run on every sync; entropy rules run only on an explicit scan. A stored rules version forces a rescan when rules change.

## Sources
- notes/items/gh-kenn-io-agentsview.md: agentsview's two-tier secret scan (read in code; unmeasured)

## History
- 2026-11-16 b46: created from agentsview
