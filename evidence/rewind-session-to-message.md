---
name: Resume a session cut back to a chosen message
kind: technique
attached_to:
  - {to: reset-context-to-break-fixation, as: technique}
---
For a follow-up, resume the agent's session truncated at a chosen earlier message, discarding the later turns, rather than appending to the full history.

## Sources
- sources/repos/BloopAI__vibe-kanban.md: executors/claude.rs passes --resume-session-at; unmeasured

## History
- 2026-11-17 b89: created from the vibe-kanban repo note
