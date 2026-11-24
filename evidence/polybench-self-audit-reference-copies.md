---
name: A submitter found 43.9% of its resolved patches near-verbatim copies of the reference fix
kind: finding
attached_to:
  - {to: benchmark-contamination, as: evidence+}
---
On SWE-PolyBench Verified, one submitter's own audit found 129 of 294 resolved patches (43.9%) near-verbatim copies of the reference fix, for 165/382 if counted unresolved; another reported 57 of 274 recalling the upstream fix (floor 217/382).

## Sources
- sources/repos/La5u__Parsimony.md: examples/polybench-python README relays the submitters' self-reported audits, not re-verified; similarity is difflib ratio ≥ 0.8; no leak path found, memorisation not ruled out

## History
- 2026-11-23 b179: created from Parsimony note item 9 (measurement lens)
