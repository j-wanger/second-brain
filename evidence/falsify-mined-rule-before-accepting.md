---
name: "Have a separate model try to falsify each mined rule"
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Before accepting a mined rule, have a separate model try to falsify it against supporting examples and every counterexample, rate whether it is repository-specific, concrete, scoped and evidenced, and cite evidence IDs in strict JSON.

## Sources
- sources/repos/SYSUSELab__RepoNorm.md: semantic/falsification.py; repository data is treated as untrusted (unmeasured)

## History
- 2026-11-17 b104: created from the RepoNorm repo study
