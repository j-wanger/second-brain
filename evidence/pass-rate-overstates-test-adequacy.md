---
name: Generated tests that pass mostly miss some reference kills
aliases: [Pass@1 vs KillComplete]
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Writing tests from requirements with the code hidden, the best configuration's tests passed 82.8% of the time but killed every mutant the reference test kills only 33.8%; passing tests reproduced about 91% of reference kills.

## Sources
- notes/items/arxiv-org-abs-2610-36584.md: Req2Test-Bench Table 4, 2,051 scored scenarios from 8 projects; graded against a single developer test, and the authors admit a kill-incomplete test can still be valid
- sources/repos/code-philia__Req2Test-Bench.md: the leaderboard repeats the paper's 82.8 and 33.8 row; with runtime packs the best row reaches 93.2 and 36.4, and KillComplete ranges 4.5 to 36.4 across ten configurations

## History
- 2026-11-16 b9: created from Req2Test-Bench
- 2026-11-17 b119: Sources line from the Req2Test-Bench repo; statement unchanged
