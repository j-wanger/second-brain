---
name: Count a mutant killed only from a parsed failing-test count
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Before applying a mutant, confirm the selected tests pass on the original code. Then count the mutant killed only from a parsed count of failing tests, never from a non-zero exit alone.

## Sources
- notes/items/gh-smixs-code-quality.md: code-quality's one-mutant proof tool restores the file after each run; exit 0 killed, 1 survived, 2 error
- notes/items/arxiv-org-abs-2605-22175.md: the released kill rule counts any failure or error and never checks the clean suite first, so a suite failing everywhere kills everything; a mutant that no longer applies must fail closed

## History
- 2026-11-16 b15: created from smixs/code-quality
- 2026-11-16 b26: Sources line from SWE-Mutation; statement unchanged
