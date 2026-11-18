---
name: Merge agent bug reports only on same function, cause and symptom
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Have a model group agent-written bug reports as duplicates only when they share the exact target function, root cause and symptom, then keep the best report per group by analysis, reproduction and fix quality.

## Sources
- sources/repos/mmaaz-git__agentic-pbt.md: utils/dedupe_bug_reports.py (unmeasured)

## History
- 2026-11-18 b142: created from the agentic-pbt repo study
