---
name: Normalise judge matches to one-to-one pairs
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Post-process a judge's matches between agent and human comments into one-to-one pairs, then match leftovers by an embedding and location affinity above 0.3 as a backup, so one human issue cannot be credited twice.

## Sources
- sources/repos/FoundryHQ-AI__swe-prbench.md: matching.py; the 0.3 threshold has no measured basis in the repo

## History
- 2026-11-17 b94: created from the SWE-PRBench repo note
