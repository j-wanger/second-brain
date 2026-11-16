---
name: Log the user's actual answer beside each judge verdict
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Store each judge verdict with spec version, probabilities and latency, and the user's actual answer beside it as a calibration label for the judge.

## Sources
- notes/items/gh-qybaihe-mu.md: src/ledger.ts

## History
- 2026-11-16 b38: created from mu
