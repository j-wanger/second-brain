---
name: Judge a subprocess by its exit status, not its stderr text
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Classify a subprocess failure by its exit status, never an allowlist of stderr text, which fails both ways: unknown warnings abort, silent failures pass. Read git through plumbing that runs no textconv filters, and treat any non-zero exit as unavailable.

## Sources
- notes/items/gh-gitleaks-gitleaks-issues-2129.md: the note's comparison with a scanner built this way
- notes/items/gh-aaif-goose-goose.md: substring failure detection over the model's own text was noisy and read the wrong message; any model-switch trigger should be a check's exit code (inferred from code)

## History
- 2026-11-16 b45: created from the gitleaks issue 2129 study
- 2026-11-17 b75: Sources line from goose
