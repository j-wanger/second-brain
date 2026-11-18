---
name: Tell the model when its rebuilt sandbox lost earlier files
kind: technique
attached_to:
  - {to: provision-sandbox-on-demand, as: technique}
---
When a new sandbox replaces an expired one, add a run-scoped system message: earlier files, packages and process state are gone, only tool-output files named in results remain, and any other path must be read first.

## Sources
- sources/repos/langfuse__langfuse.md: worker/src/features/in-app-agent/runtime/agent.ts, SANDBOX_WORKSPACE_RESET_INSTRUCTION; a system message, not a transcript message (unmeasured)

## History
- 2026-11-18 b138: created from the langfuse repo study
