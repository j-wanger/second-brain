---
name: Log raw tokens and model per call; compute cost afterwards
aliases: [recomputable cost]
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Write prompt tokens, completion tokens and model name for every call, and compute dollars afterwards from a versioned price table, so costs can be recomputed when prices change.

## Sources
- notes/items/arxiv-org-abs-2407-01502.md: logging_utils.py writes per-call token records; Section 4 says to report raw tokens
- notes/items/arxiv-org-abs-2604-22750.md: sums the provider's usage fields per round (prompt, completion, cache creation, cache read, cached tokens) as a plain usage ledger

## History
- 2026-11-16 b9: created from AI Agents That Matter
- 2026-11-16 b9: Sources line from the agent token consumption paper; statement unchanged
