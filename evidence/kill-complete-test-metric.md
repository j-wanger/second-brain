---
name: "Count a generated test adequate only if it kills every mutant the reference test kills"
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
A generated test counts as kill-complete only if it passes on the real code and fails on every mutant the developers' test kills, with flaky and dropped mutant pairs excluded from the set.

## Sources
- sources/repos/code-philia__Req2Test-Bench.md: req2test/score.py and docs/metrics.md

## History
- 2026-11-17 b119: created from the Req2Test-Bench repo
