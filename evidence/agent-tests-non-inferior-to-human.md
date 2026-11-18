---
name: "Recent models' tests were no weaker than human project tests"
kind: finding
attached_to:
  - {to: agent-tests-judged-per-test-not-by-author, as: evidence+}
---
Scoring hundreds of tests per corpus under one protocol, one study found tests written by recent Claude models no weaker than human-written corpora from projects such as Django and Pandas, by one-sided non-inferiority bounds.

## Sources
- sources/repos/doug-leith__claude-python-test-quality.md: README of the paper's reproducibility archive; per-corpus numbers and bounds are in the archive and paper, not read

## History
- 2026-11-17 b122: created from the claude-python-test-quality repo note
