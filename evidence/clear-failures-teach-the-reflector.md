---
name: A reflector learned corrections only from clearly failing runs
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence+}
---
A reflective memory recovered late only after clearly failing runs: a tail of low-scoring failures lifted AppWorld 16 to 36, near-miss tails did not, and an error-heavy block added 10 verification rules against 3 for a false-success-heavy block.

## Sources
- sources/repos/DylanZSZ__Memory-Collapse-Eval.md: appworld stream-design and swap analyses; gpt-5.4-mini, 9 orderings mostly one build each, n=2 builds for the blocks; a later note calls the false-success classification doubtful

## History
- 2026-11-17 b92: created from the Memory-Collapse-Eval repo study
