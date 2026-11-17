---
name: Score each test function alone against one bug reversed
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Run each test function alone on the buggy code and on the code with one bug reversed; a bug is found if some function fails on buggy and passes on fixed. Report useful functions over total; hangs fail.

## Sources
- notes/items/arxiv-org-abs-2605-15229.md: PBT-Bench eval/run_pbt.py evaluate_bugs, 30 s per function

## History
- 2026-11-16 b26: created from PBT-Bench
- 2026-11-17 b92: Sources line from the PBT-Bench repo study
- 2026-11-17 f-b92: PBTbench repository line removed (verifier b92, log 13674): the b26 line already cites the same run_pbt.py function
