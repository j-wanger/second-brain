---
name: Count lesson claims that name what the record never showed
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
---
Check a model-written lesson against the failure record it read: every test name it mentions must name a selected test and every exception name must appear in the record. Count unsupported claims; this does not judge causal correctness.

## Sources
- sources/repos/Weypher__agent-failure-memory.md: m1/claims.py, regexes for test_ names and Error, Exception or Warning names (unmeasured)

## History
- 2026-11-17 b108: created from the failure-memory study's repo
