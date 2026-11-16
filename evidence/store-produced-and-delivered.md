---
name: Store each tool result both as produced and as delivered
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
For each call, store the full tool result and the text delivered to the model, then replay stored results through the truncation step model-free, as a test per pipeline boundary.

## Sources
- notes/items/arxiv-org-abs-2610-36114.md: Sec. III-B replay; CI tests per boundary proposed in Sec. VII

## History
- 2026-11-16 b19: created from the tool-output delivery-loss paper
