---
name: A fresh one-decision triage agent on each tick
kind: technique
attached_to:
  - {to: one-unit-per-fresh-session, as: technique}
---
On each daemon tick, spawn a narrow ephemeral agent that makes one decision, such as whether to wake the supervisor agent, and exits, so no context accumulates across ticks.

## Sources
- sources/repos/gastownhall__gastown.md: Boot in internal/boot/boot.go and docs/design/dog-infrastructure.md; unmeasured

## History
- 2026-11-17 b127: created from the Gas Town repo study; bounded-cycle-result-sentinel relaunches the long-lived agent itself, this one a separate one-decision agent
