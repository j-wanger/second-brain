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
- notes/items/arxiv-org-abs-2601-14470.md: price per call with cache reads, since input tokens are cheap and cacheable while output and reasoning drive dollars; key the ledger by stage so cost per variant is a column
- notes/items/arxiv-org-abs-2510-11977.md: HAL normalises provider usage into fresh input, cache write, cache read and output tokens before pricing, and stops cost logging before grading so a judge's spend is not billed to the agent
- notes/items/arxiv-org-abs-2610-03675.md: the note keeps token counts, cached tokens included, beside dollars, since prices change (unmeasured)

## History
- 2026-11-16 b9: created from AI Agents That Matter
- 2026-11-16 b9: Sources line from the agent token consumption paper; statement unchanged
- 2026-11-16 b11: Sources line from Tokenomics
- 2026-11-16 b16: Sources line from the Holistic Agent Leaderboard; statement unchanged
- 2026-11-16 b18: Sources line from FrugalEvo; statement unchanged
