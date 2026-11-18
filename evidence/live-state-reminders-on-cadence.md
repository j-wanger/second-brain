---
name: Inject live state as reminders on a turn cadence
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Before each model call, pluggable collectors read live runtime state, such as todo items and plan mode, and inject it as a reminder message, each firing only after its own number of turns since it last fired.

## Sources
- sources/repos/opendev-to__opendev.md: attachments/mod.rs and loop_state.rs; a separate nudge fires after 10 turns (unmeasured)

## History
- 2026-11-18 b147: created from the OpenDev repo study
