---
name: Release parallel agents only after a leader shows activity
kind: technique
attached_to:
  - {to: cap-parallel-agents-at-the-constraint, as: technique}
---
Start the first agent alone; release the others when it produces real model activity, prose or a tool call, or when a stagger delay elapses. A separate cap limits how many run at once.

## Sources
- sources/repos/umputun__revmux.md: app/pipeline/stagger.go; read, not run

## History
- 2026-11-18 b161: created from the revmux repo note
