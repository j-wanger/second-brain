---
name: Cap and flag a subagent's result for the parent
kind: technique
attached_to:
  - {to: fan-out-only-for-separable-work, as: technique}
---
Cap a subagent's result at 50 KB for the parent, mark it partial when interrupted, and warn when the subagent made at most one tool call, telling the parent to call the tool directly next time.

## Sources
- sources/repos/opendev-to__opendev.md: agents/spawn.rs and react_loop/helpers/analysis.rs (unmeasured)

## History
- 2026-11-18 b147: created from the OpenDev repo study
