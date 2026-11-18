---
name: Mark a subagent's non-normal outcome with a note that states state
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
Append an explicit note to a subagent result that ended stopped, aborted or steered, so the parent cannot mistake partial output for a completed result. Each clause states state, never an instruction, and never names the tool to avoid.

## Sources
- sources/repos/tintinweb__pi-subagents.md: src/status-note.ts; empty for a clean completion (unmeasured)

## History
- 2026-11-18 b160: created from the pi-subagents repo study
