---
name: Inject live state as reminders on a turn cadence
kind: technique
attached_to:
  - {to: memory-timing-schedule, as: technique}
---
Before each model call, pluggable collectors read live runtime state, such as todo items and plan mode, and inject it as a reminder message, each firing only after its own number of turns since it last fired.

## Sources
- sources/repos/opendev-to__opendev.md: attachments/mod.rs and loop_state.rs; a separate nudge fires after 10 turns (unmeasured)

## History
- 2026-11-18 b147: created from the OpenDev repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to memory-timing-schedule (consolidation): injects live state on per-collector turn cadences, a memory schedule choice
