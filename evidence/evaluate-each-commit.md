---
name: "Run the full evaluation after each agent step, keyed by commit"
kind: technique
attached_to:
  - {to: score-final-state, as: technique}
---
After each agent step, run the full evaluation and store the per-test results under that step's commit hash, so scores can be read over the whole run, not only at its end.

## Sources
- notes/items/gh-commit-0-commit0.md: Commit0 harness record_test_for_each_commit

## History
- 2026-11-16 b14: created from Commit0
- 2026-11-17 b120: Sources line from the Commit0 repo study; statement unchanged
- 2026-11-17 f-b120: verifier b120 (log 16752): commit0 repo Sources line removed; notes/items/gh-commit-0-commit0.md already cites record_test_for_each_commit
