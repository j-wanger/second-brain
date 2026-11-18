---
name: The recall leader lost on answer quality
kind: finding
attached_to:
  - {to: separate-retrieval-from-use, as: evidence+}
---
On 60 LongMemEval questions one memory system led recall@5 (0.979 against 0.951) yet trailed on answers (0.450 against 0.583); for both, 96% to 100% of failures had the gold evidence retrieved.

## Sources
- sources/repos/basicmachines-co__basic-memory.md: matrix-v2-summary.md; fixed small answerer, one competitor in a non-default setup, the authors' own product

## History
- 2026-11-17 b116: created from the Basic Memory repo note
