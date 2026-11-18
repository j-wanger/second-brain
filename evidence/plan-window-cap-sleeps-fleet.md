---
name: Sleep every agent on a login once its plan window passes a cap
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
When 90% of a plan's 5-hour or 7-day usage window is used, every agent on that login sleeps with its messages queued until the window resets; with usage unknown the cap fails open rather than stopping the fleet.

## Sources
- sources/repos/enes-alatas__spool.md: plancap.go and ADR-0047; an operator can resume early or change the thresholds

## History
- 2026-11-17 b123: created from the spool repo study
