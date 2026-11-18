---
name: One clean review round was not convergence
kind: finding
attached_to:
  - {to: flat-curve-is-not-convergence, as: evidence+}
---
Across a 12-round unprimed review loop, confirmed correctness findings ran 15,10,1,0,3,0,5,2,4,1,0: round 4 found none and round 5 found a security bug. Rounds steered at the last fixes missed a showstopper one unprimed round found.

## Sources
- sources/repos/eous__turnstone-memory.md: two branch campaigns with agent reviewers; the memory now requires 2+ consecutive clean rounds

## History
- 2026-11-17 b123: created from the turnstone-memory repo study
