---
name: Report the answer key's ceiling beside each score
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Audit the answer key once, count the items no correct system could score, and report the resulting ceiling beside each score. A score above the ceiling means credit for matching wrong gold answers.

## Sources
- notes/items/dev-to-penfieldlabs-we-audited-locomo-64-of-the-answer-key-is-wrong-and-the-judg.md: the audit computes per-category ceilings; reporting the ceiling beside each score is the note's proposal for planted bugs, inferred, not tested
- notes/items/gh-chenyi6758-source-mutest.md: mutest has no equivalent-mutant handling, so survivors include mutants no test can kill and the score ceiling is unknown

## History
- 2026-11-16 b20: created from the LoCoMo audit post
- 2026-11-17 b70: Sources line added, from mutest
