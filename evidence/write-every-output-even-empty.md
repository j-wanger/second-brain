---
name: Write every output file of a graded run, even when empty
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Every control always writes stdout, stderr, combined output, exit code and reward, even when empty, since empty output is itself evidence and a disputed result can then be checked by reading files.

## Sources
- notes/items/gh-bugyal-skeptic.md: internal/check/run.go

## History
- 2026-11-16 b21: created from skeptic
