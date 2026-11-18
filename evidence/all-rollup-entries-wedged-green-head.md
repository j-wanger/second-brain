---
name: "Judging superseded CI runs wedged a green head"
kind: finding
attached_to:
  - {to: bind-check-to-hash, as: evidence+}
---
On one PR with 31 CI rollup entries (16 current runs, all green, plus a superseded run's cancelled and failed history), a helper judging every entry exited 1; keeping the newest entry per check name reported green.

## Sources
- sources/repos/prime-radiant-inc__shepherd-pr.md: docs/testing.md, one live read-only run on one PR; the rest of the suite uses fixtures

## History
- 2026-11-18 b149: created from the shepherd-pr repo study
