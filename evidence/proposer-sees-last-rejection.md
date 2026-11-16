---
name: Fit the latest rejected change into the proposer's capped context, or stop
kind: technique
attached_to:
  - {to: mutation-reads-the-population, as: technique}
---
Fill the proposer's byte-capped context in a fixed order: one current failure, then the latest experiment, then diagnosis counts. If the latest rejected experiment does not fit, raise an error rather than let the proposer repeat it.

## Sources
- notes/items/gh-quqxui-rsi-flow.md: RSI-Flow's make_proposal_context, default 4000 bytes; diagnosis passes allowlisted counts only; unmeasured

## History
- 2026-11-16 b23: created from RSI-Flow
