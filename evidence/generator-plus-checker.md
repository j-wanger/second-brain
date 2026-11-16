---
name: Test with generated inputs and a checker, not fixed outputs
aliases: [property checking, oracle over expected values]
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Fixed expected outputs invite encoding whatever the code does, so the test becomes the maker's report. Generate inputs that reach interesting state and check an independent property or oracle.

## Sources
- notes/items/danluu-com-agentic-testing.md: quotes Yossi Kreinin; structured random inputs appeared in only 10 of 160 runs

## History
- 2026-11-16 b4: created from Dan Luu's agentic testing post
