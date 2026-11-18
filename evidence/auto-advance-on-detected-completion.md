---
name: Launch the next phase when the last one is detected complete
kind: technique
attached_to:
  - {to: one-unit-per-fresh-session, as: technique}
---
When a session goes idle, a transition table checks the task's flag, the session's phase label, completion (the expected artifact type, or a model-extracted next-step prompt) and that no session for the next phase exists, then launches it.

## Sources
- sources/repos/humanlayer__humanlayer.md: check-auto-advance.ts; fire-and-forget after ready_for_input (unmeasured)

## History
- 2026-11-17 b131: created from the HumanLayer monorepo study
