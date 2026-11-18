---
name: A steering note fires once and re-arms only after recovery
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Arm each monitored failure mode per prompt; when a check crosses its threshold, inject the note once and disarm it, and re-arm only after a later check scores it below threshold, so the agent is not nagged repeatedly.

## Sources
- sources/repos/dbreunig__pi-mast-steer.md: the extension's hysteresis over five failure modes (unmeasured)

## History
- 2026-11-17 b121: created from the pi-mast-steer repo study
