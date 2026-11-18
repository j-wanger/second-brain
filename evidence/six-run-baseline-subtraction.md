---
name: Grade generated tests against reference and bare-suite runs
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Per instance, run the candidate tests, the reference tests and the bare existing suite, each before and after the reference fix in a fresh container, and bucket every test as pass, fail or missing.

## Sources
- notes/items/arxiv-org-abs-2406-12952.md: SWT-Bench src/run_evaluation.py run_instance; the bare suite gives a baseline to subtract
- notes/items/gh-logic-star-ai-swt-bench.md: repo run_evaluation.py; base_pre/base_post is the control
- notes/items/gh-logic-star-ai-swt-bench.md: missing or errored-after tests are an unmatched bucket
- sources/repos/logic-star-ai__swt-bench.md: run_evaluation.py runs pred, gold and base, each pre and post the gold code patch

## History
- 2026-11-16 b25: created from SWT-Bench
- 2026-11-16 b28: Sources line added, from the SWT-Bench repo
- 2026-11-16 b28: Sources line added, second line from the SWT-Bench repo (unmatched bucket)
- 2026-11-18 b139: Sources line from a second SWT-Bench repo study
