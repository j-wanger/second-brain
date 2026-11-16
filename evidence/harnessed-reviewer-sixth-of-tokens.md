---
name: A code-bounded reviewer used a sixth of the tokens at similar recall
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
On one model, a reviewer whose code owns selection, coverage and line numbers got 37.8% precision, 11.7% recall and 352K tokens per review; a general coding agent got 15.9%, 12.7% and 2,062K tokens.

## Sources
- notes/items/gh-alibaba-open-code-review.md: the vendor's own README table, an image, not reproduced

## History
- 2026-11-16 b36: created from the ocr repo
