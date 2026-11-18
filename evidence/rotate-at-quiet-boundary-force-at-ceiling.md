---
name: Arm a session rotation at one fill level and force it at a higher one
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Arm a rotation to a fresh session when window fill passes 40% and run it at the next quiet boundary with no queued work; past 70% run it before more queued work, so a never-idle agent still rotates.

## Sources
- sources/repos/enes-alatas__spool.md: rotation.go and actor.go; fill is read from the turn's last API call usage, since the CLI reports none

## History
- 2026-11-17 b123: created from the spool repo study
