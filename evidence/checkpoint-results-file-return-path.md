---
name: Long agent jobs checkpoint to a file and return its path
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
A long-running classifier agent atomically rewrites one result file with every completed entry after each group and returns only the file's path, so a timeout or output limit leaves the finished work.

## Sources
- sources/repos/eth-sri__testsuitebench.md: failure_attribution.py prompt; the checkpoint file is authoritative, and failures are not returned inline

## History
- 2026-11-17 b124: created from the TestSuiteBench repo study
