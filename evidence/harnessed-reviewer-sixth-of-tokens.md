---
name: A code-bounded reviewer used a sixth of the tokens at similar recall
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
On one model, a reviewer whose code owns selection, coverage and line numbers got 37.8% precision, 11.7% recall and 352K tokens per review; a general coding agent got 15.9%, 12.7% and 2,062K tokens.

## Sources
- notes/items/gh-alibaba-open-code-review.md: the vendor's own README table on its own AACR-Bench, an image, not reproduced; likely the same system and comparison as structured-reviewer-cheaper-and-better (best F1 25.1% in both), whose caveats apply: likely same-group dataset, LLM-judge matching
- conflicts with: reviewer-ninth-of-tokens-lower-recall

## History
- 2026-11-16 b36: created from the ocr repo
- 2026-11-16 f-b36: Sources line links structured-reviewer-cheaper-and-better and carries its caveats (verifier b36, log 4885: near-duplicate cost finding for the same system, not checked by b36); kept separate because the README row's numbers differ from that statement's
- 2026-11-17 b112: conflicts-with line: a later README text of the same comparison gives about 1/9 of the tokens
