---
name: An overreach check caught a callee skill turning a comment into a test
kind: finding
attached_to:
  - {to: flag-unrequested-changes, as: evidence+}
---
Evaluating a skill other skills call, an overreach check caught agents turning a descriptive comment into a new test in 7 of 24 pipeline runs on three hosts; narrowing the rule cut it to 0 of 27.

## Sources
- sources/repos/EveryInc__compound-engineering-plugin.md: the task text must be exactly what a caller would pass, since a looser task read as permission to do more; one eval pack, per-scenario trial counts not stated

## History
- 2026-11-17 b93: created from the compound-engineering plugin repo study
