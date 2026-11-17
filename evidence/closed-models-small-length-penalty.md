---
name: Closed models lost little to blank padding
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence-}
---
With 30K tokens of whitespace padding, GPT-4o lost 0 to 7.0 points across tasks and Gemini GSM8K rose 6.2; Claude MMLU fell 67.6, an outlier.

## Sources
- notes/items/arxiv-org-abs-2510-05381.md: Table 2; closed models' retrieval not measured; a likely duplicated Claude row and unclear Claude version; limits only the pure-length share of the accuracy cost, not the token cost the statement names

## History
- 2026-11-16 b58: created from "Context Length Alone Hurts LLM Performance Despite Perfect Retrieval"
