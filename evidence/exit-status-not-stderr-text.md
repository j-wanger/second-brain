---
name: Judge a subprocess by its exit status, not its stderr text
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Classify a subprocess failure by its exit status, never an allowlist of stderr text, which fails both ways: unknown warnings abort, silent failures pass. Read git through plumbing that runs no textconv filters, and treat any non-zero exit as unavailable.

## Sources
- notes/items/gh-gitleaks-gitleaks-issues-2129.md: the note's comparison with a scanner built this way

## History
- 2026-11-16 b45: created from the gitleaks issue 2129 study
