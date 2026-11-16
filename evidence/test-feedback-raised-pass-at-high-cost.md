---
name: Test-failure feedback raised pass rate at many times the cost
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence+}
  - {to: cost-beside-accuracy, as: evidence+}
---
Rebuilding stubbed libraries, Claude 3.5 Sonnet passed 17.8% with no feedback, 18.8% with lint after edits and 29.3% with test-failure output, costing about $1.55, $12.47 and $99.39. The feedback tests were the graded tests.

## Sources
- notes/items/gh-commit-0-commit0.md: Commit0 paper, Stage 1/2/3 on the lite split; feedback toward visible graded tests

## History
- 2026-11-16 b14: created from Commit0
