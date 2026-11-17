---
name: "Pad the baseline with whitespace to a variant's length"
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Before crediting a long context variant, run the baseline once padded with whitespace to the variant's token count, separating the length effect from the content effect; record each variant's token count.

## Sources
- notes/items/arxiv-org-abs-2510-05381.md: the note's one-off calibration, adapted from the paper's whitespace padding

## History
- 2026-11-16 b58: created from "Context Length Alone Hurts LLM Performance Despite Perfect Retrieval"
