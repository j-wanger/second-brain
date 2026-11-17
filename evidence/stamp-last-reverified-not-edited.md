---
name: Stamp a memory entry when re-verified, never when edited
kind: technique
attached_to:
  - {to: memory-fit-for-use, as: technique}
---
Give each learned memory entry a last-confirmed stamp, bumped only when its content is re-verified, never on an edit, and list entries last confirmed more than 40% of the run ago, so staleness reads as risk.

## Sources
- sources/repos/Infini-AI-Lab__hermit.md: core.md and agenda.md (hold every fact as a fact at a time); mwm_core/staleness.py OLD_TICKS_FRAC = 0.4

## History
- 2026-11-17 b96: created from the Hermit repo's world-model materials
