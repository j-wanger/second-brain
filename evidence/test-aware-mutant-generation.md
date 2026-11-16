---
name: Show the bug planter the tests it must evade
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Give the model the task statement, reference code and existing tests, and ask for one same-signature mutant that passes those tests but fails a larger hidden oracle suite.

## Sources
- notes/items/arxiv-org-abs-2609-35841.md: Sec. 3, temperature 0, one shot; free-form prompt beat a forced template, and the model mattered more than wording (Table 4)

## History
- 2026-11-16 b27: created from the test-aware mutant generation paper
