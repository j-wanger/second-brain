---
name: Tell the proposer outcomes are hindsight, not runtime observations
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
---
In the reflection prompt, say that outcomes are hindsight feedback, never runtime observations, so the proposer does not write grading facts into the candidate it edits.

## Sources
- notes/items/gh-tianyucodings-jevharness.md: JevHarness propose_impl instruction; unmeasured; it pulls against carry-facts-into-candidate, which tells the proposer to copy revealed facts in

## History
- 2026-11-16 b24: created from JevHarness
