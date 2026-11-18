---
name: "Failure causes sat on disk where the reporting tool never looked"
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
In one agent fleet's store, 3,030 of 3,030 failure rows had an empty cause, yet 36 of 52 runs marked UNEXPLAINED had a readable cause in their local stderr log, which the reporting tool never read.

## Sources
- sources/repos/saphan-ai__proven.md: Proven hackathon/planning/answers/scribe.md; one fleet's store; counts are lower bounds assigned by hand

## History
- 2026-11-18 b154: created from the Proven repo study
