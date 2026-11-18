---
name: "Add mutants where the suite is blind"
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Grow the mutant set where tests are blind: ask for 2 more mutants on each line with a survivor, mutate uncovered lines, and cover lines that tests run but no mutant touches.

## Sources
- notes/items/arxiv-org-abs-2602-08146.md: Sec 3.6 MT_ENHANCE; S3 in python_eval/mutant.py
- sources/repos/jmueducn__AdverTest.md: repo study, python_eval/enhance.py draws new mutants from survived-mutant lines and uncovered lines

## History
- 2026-11-16 b55: created, from the AdverTest paper note
- 2026-11-17 b134: Sources line from the AdverTest repo study
