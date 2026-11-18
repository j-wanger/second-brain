---
name: Run a model audit several times in rotated file order, then merge
kind: technique
attached_to:
  - {to: union-of-checkers-catches-more, as: technique}
---
Run a read-only headless agent audit three times, each reading the files in a different order (rotated, reversed on even runs), then merge the three reports with a fourth call that has no tools, keeping the raw runs.

## Sources
- sources/repos/avtak__divan.md: scripts/audit_docs.sh, the documentation drift audit; the numbers that motivated three runs are in llm-drift-audit-found-half

## History
- 2026-11-17 b115: created from the divan repo study
