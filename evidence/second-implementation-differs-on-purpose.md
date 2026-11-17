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
- 2026-11-17 b75: Sources line from ExLabel
- 2026-11-17 f-b75: ExLabel Sources line removed (verifier b75, log 11579): it gives an independent implementation plus a grep, not one written to differ on purpose; moved to independent-implementation-and-exact-string-grep
