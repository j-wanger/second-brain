---
name: Make the second correct implementation differ where narrow tests latch on
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
To catch narrow tests, write the second correct implementation to differ on purpose in helper names, error message text, order of unordered output and internal call order; a minimal implementation doing only what the intent states catches wide tests.

## Sources
- notes/items/openai-com-index-why-we-no-longer-evaluate-swe-bench-verified.md: the note author's inference from the narrow and wide categories; not measured
- notes/items/arxiv-org-abs-2610-39417.md: proposed running each holdout test against a second independent correct implementation, plus a grep for exact-string assertions on messages the brief does not state, to catch over-specified tests without a model (inferred)

## History
- 2026-11-16 b10: created from OpenAI's SWE-bench posts
- 2026-11-17 b75: Sources line from ExLabel
