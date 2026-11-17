---
name: Blank comments and docstrings before regex-grading code
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Grade agent-written code with deterministic regex checks, after blanking comments and docstrings with the language tokenizer, so a pattern the code only mentions does not count.

## Sources
- notes/items/arxiv-org-abs-2603-03456.md: constraint_drift/code_scan.py; the authors found the regex more reliable than their model judge (unmeasured)
- sources/repos/Constraint-Drift__constraint-drift.md: CHANGELOG records that comments merely naming the pattern were scored as code before the fix; bare string literals blanked too

## History
- 2026-11-16 b12: created from the asymmetric goal drift study
- 2026-11-17 b91: Sources line added, from the study's repository
