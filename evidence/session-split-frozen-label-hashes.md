---
name: Split judge evaluation by session and freeze label hashes before scoring
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
Evaluate a judge on a train and holdout split made by session, not by item, with the hashes of the labels frozen before any scoring, so labels cannot shift toward the results.

## Sources
- notes/items/gh-acoyfellow-write-judge.md: receipts/eval.json over 659 local pi sessions

## History
- 2026-11-16 b66: created from write-judge
