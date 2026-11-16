---
name: Grade generated tests against reference and bare-suite runs
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Per instance, run the candidate tests, the reference tests and the bare existing suite, each before and after the reference fix in a fresh container, and bucket every test as pass, fail or missing.

## Sources
- notes/items/arxiv-org-abs-2406-12952.md: SWT-Bench src/run_evaluation.py run_instance; the bare suite gives a baseline to subtract

## History
- 2026-11-16 b25: created from SWT-Bench
