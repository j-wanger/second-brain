---
name: An audit of a memory benchmark corrected some gold answers
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
An audit read 20 of 45 questions of a memory benchmark against every gold file in full and corrected 4 gold answers, mostly over-specified ones.

## Sources
- sources/repos/basicmachines-co__basic-memory.md: the xAFS audit of 2026-09-03; 20 of 45 questions sampled

## History
- 2026-11-17 b116: created from the Basic Memory repo note
- 2026-11-17 f-b116: narrowed to the in-repo xAFS audit (verifier b116: the LoCoMo audit is already answer-key-errors-cap-the-score, which now carries the Basic Memory line)
