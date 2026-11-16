---
name: Fail a test run whose executed tests differ from those collected
aliases: [test receipts, skips count as failures]
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
A test run fails if the collected test IDs differ from the executed IDs, and skips count as failures, so tests that silently did not run cannot pass.

## Sources
- notes/items/gh-dagoste-squadra.md: Squadra's parallel test runner writes a started-test journal and a receipt per worker
- notes/items/gh-int128-parallel-test-action.md: a sharding action fails if a working-tree test file is in no shard; per-job shard computation could otherwise leave a file running nowhere while CI stays green (unmeasured)
- notes/items/gh-actions-runner-images-issues-8755.md: an environment change can turn a test that guards on a platform feature into a silent SKIP, so check for new SKIP lines after the change (the note's rule; unverified case)
- notes/items/gh-rwx-research-captain.md: Captain's retry verification and the note's proposal: compare the tests that should run with those that reported, and treat any gap as an error

## History
- 2026-11-16 b8: created from Squadra
- 2026-11-16 b21: Sources line from parallel-test-action; statement unchanged
- 2026-11-16 b35: Sources line added from the runner-images C: drive issue
- 2026-11-16 b38: Sources line from Captain
