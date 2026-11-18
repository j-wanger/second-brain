---
name: Split malformed judge batches in half
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
When a batched model classifier returns malformed output, split the batch in half recursively, keeping successful cases and every attempt's cost; a failed singleton stops recovery, so calls stay at most 2N-1. An unknown verdict is not retried.

## Sources
- sources/repos/eth-sri__testsuitebench.md: classifier_retry.py; children run sequentially inside the original worker slot

## History
- 2026-11-17 b124: created from the TestSuiteBench repo study
