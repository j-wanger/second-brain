---
name: Supervisor merges on green; a fresh agent only for red
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
The agent stops once its pull request is open. A supervisor polls checks each tick, merges on green without an agent, and on red starts a fresh fix agent with the failing checks named, up to 3 attempts before blocking.

## Sources
- sources/repos/common-pattern__claudeflow.md: internal/tick/ci.go; fixAttempts default 3, after which the branch is left for a human; unmeasured

## History
- 2026-11-17 b120: created from the claudeflow repo study
