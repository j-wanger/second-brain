---
name: Make the second correct implementation differ where narrow tests latch on
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
To catch narrow tests, write the second correct implementation to differ on purpose in helper names, error message text, order of unordered output and internal call order; a minimal implementation doing only what the intent states catches wide tests.

## Sources
- notes/items/openai-com-index-why-we-no-longer-evaluate-swe-bench-verified.md: the note author's inference from the narrow and wide categories; not measured

## History
- 2026-11-16 b10: created from OpenAI's SWE-bench posts
