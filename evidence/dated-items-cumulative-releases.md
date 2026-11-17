---
name: Date every benchmark item and keep cumulative named releases
kind: technique
attached_to:
  - {to: benchmark-contamination, as: technique}
---
Give every item a release date and freeze the set as cumulative named releases; score each model on items dated after its training cutoff beside the full set, and compare results only within one release.

## Sources
- notes/items/gh-livecodebench-livecodebench.md: LiveCodeBench's contest_date per problem, release_v1 (400 problems) to release_v6 (1055), date-window filter applied after the run in compute_scores.py

## History
- 2026-11-17 b77: created from LiveCodeBench
