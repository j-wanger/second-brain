---
name: Assign confidence by a rule over signals, rechecked against outcomes
kind: technique
attached_to:
  - {to: confidence-from-outcome-records, as: technique}
---
The model writes the answer; a separate rule assigns confidence. Start at the base rate, record each reply's observable signals and whether it was right, group by signals, and recheck the groups weekly with a calibration table.

## Sources
- notes/items/rumple-github-io-blog-2026-10-20-asking-llm-for-confidence-html.md: the post's five-step procedure; no experiments, and its groups need hundreds of outcomes

## History
- 2026-11-16 b66: created from the post on asking an LLM for confidence
