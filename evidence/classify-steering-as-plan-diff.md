---
name: Classify mid-task steering and apply it as a minimal plan diff
kind: technique
attached_to:
  - {to: busy-agent-input-steered-or-queued, as: technique}
---
Wrap a user's mid-task hint in an instruction to classify it as add, modify or cancel task, or extra context, and change only the affected plan tasks; a small fast model acknowledges the hint at once.

## Sources
- sources/repos/google-gemini__gemini-cli.md: utils/fastAckHelper.ts; tasks are not cancelled unless the user explicitly cancels them; unmeasured

## History
- 2026-11-17 b129: created from the Gemini CLI repo study
