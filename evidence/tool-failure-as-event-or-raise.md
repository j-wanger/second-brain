---
name: A tool failure becomes an event the model sees, unless that tool is set to abort
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Write a tool failure into the run's record as an event the model sees on its next turn by default; a per-tool setting, overriding the run's mode, makes that tool's failure abort the run instead.

## Sources
- sources/repos/BoundaryML__baml.md: runner.baml appends ToolFailed events; on_error per tool wins, null inherits the run's mode

## History
- 2026-11-17 b90: created from the BAML repo
