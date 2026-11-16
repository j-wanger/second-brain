---
name: Always run tests that selection once skipped and a fuller run caught
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Always run an escape list: test files that failed on a fuller run after selection skipped them, each admitted once a same-commit rerun confirms the failure. It pays only if misses recur in the same files.

## Sources
- notes/items/research-google-pubs-speculative-testing-at-google-with-transition-prediction.md: proposed as a deterministic one-feature form of the paper's target-history feature; unmeasured

## History
- 2026-11-16 b40: created from Google's speculative testing paper
