---
name: Reject training cases that overlap a sealed test item
kind: technique
attached_to:
  - {to: benchmark-contamination, as: technique}
---
Before training on generated cases, reject any that shares a six-word sequence with a sealed test request (digits normalized) or has word-set Jaccard similarity of 0.7 or more with one.

## Sources
- sources/repos/ricodoco__Governance-Agents.md: exp5/flagger/overlap_check.py; paraphrase below the threshold passes (unmeasured)

## History
- 2026-11-18 b152: created from the Governance-Agents repo study
