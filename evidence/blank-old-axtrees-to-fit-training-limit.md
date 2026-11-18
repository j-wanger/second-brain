---
name: Blank earlier page trees to fit long web trajectories
kind: technique
attached_to:
  - {to: mix-agent-training-data, as: technique}
---
To fit a web trajectory under a 70000-character training limit, blank the accessibility trees in earlier observations, trim the last observation by the remaining overflow, and add an inline trim notice.

## Sources
- sources/repos/neulab__agent-data-protocol.md: scripts/trim_web_observation.py

## History
- 2026-11-18 b144: created from the Agent Data Protocol repo
