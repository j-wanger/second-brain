---
name: A declined approval returns a failure that forbids an equivalent retry
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
When the user declines a proposed tool call, return a failed tool result saying the action was not completed, forbid retrying it or an equivalent action unless the user asks, and ask how to continue; a successful call gets none.

## Sources
- sources/repos/langfuse__langfuse.md: worker/src/features/in-app-agent/runtime/human-in-the-loop.ts (unmeasured)

## History
- 2026-11-18 b138: created from the langfuse repo study
