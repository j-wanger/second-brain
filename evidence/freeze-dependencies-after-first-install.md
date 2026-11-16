---
name: Freeze dependency versions after the first good install
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Freeze a task environment's dependency versions after the first good install and reuse them, so a grade does not drift because a package updated.

## Sources
- notes/items/arxiv-org-abs-2505-20411.md: SWE-rebench appendix G

## History
- 2026-11-16 b16: created from SWE-rebench
