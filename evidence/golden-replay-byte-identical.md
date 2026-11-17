---
name: A golden replay test pins what the model is sent
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Require byte-identical model requests over recorded episodes, with prompts pinned by hash, so a harness change cannot silently change what the agent sees.

## Sources
- notes/items/arxiv-org-abs-2611-03223.md: ARCBench golden replay over 1,819 recorded episodes

## History
- 2026-11-16 b59: created from ARCBench
