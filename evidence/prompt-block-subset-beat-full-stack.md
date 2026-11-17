---
name: One prompt block alone beat the full five-block stack on a small model
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
On Llama-8B HotpotQA over 10 seeds, the Tool Use block alone scored F1 0.233 and the full five-block system prompt 0.177 (paired t-test p = 0.023). Only this cell has 10 seeds; Tool Use bundles the answer protocol.

## Sources
- notes/items/arxiv-org-abs-2605-05716.md: section 4.2; a single-author preprint with no code; a length-matched filler control points to content, not token count

## History
- 2026-11-17 b80: created from the prompt-component factorial study
