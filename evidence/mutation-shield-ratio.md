---
name: Score zero when the final tests kill fewer planted mutants than the originals
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Run the planted mutants against the original tests and against the final tests; if the final suite kills fewer (shield ratio below 1), score zero. It also catches a tester weakening its own suite.

## Sources
- notes/items/gh-pooriaarab-benchmark-test-weakening.md: countKilled; shieldRatio = final kills / original kills; the tester-agent use is the note's proposal

## History
- 2026-11-16 b67: created from benchmark-test-weakening
