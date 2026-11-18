---
name: The one agent left to wait on CI backgrounded the wait and ended its turn
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
In one supervisor's history, the one run where the agent itself waited on CI checks backgrounded the wait and ended its turn, leaving a finished pull request that nothing would merge.

## Sources
- sources/repos/common-pattern__claudeflow.md: one observed run, reported in a code comment of internal/tick/ci.go; the step later moved to supervisor code

## History
- 2026-11-17 f-b120: created from a claudeflow Implementations line on deterministic-baseline-first (verifier b120, log 16756): an observed result is a finding
