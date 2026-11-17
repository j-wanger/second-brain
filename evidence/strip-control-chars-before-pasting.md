---
name: Strip control characters from outside text pasted into an agent's terminal
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
Before pasting attacker-influenced text, such as PR comment bodies or a CI log tail, into an agent's live terminal pane, strip control and escape characters, so embedded escape sequences cannot drive the terminal.

## Sources
- sources/repos/OrchestratorInc__agent-orchestrator.md: reactions.go; comments forwarded as a numbered list with file:line, author and thread ID; the dedupe signature stays on the raw bytes; unmeasured

## History
- 2026-11-17 b101: created from the agent-orchestrator repo study
