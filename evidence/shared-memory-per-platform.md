---
name: One memory folder per chat platform, one workspace per thread
status: dropped
kind: technique
attached_to:
  - {to: memory-can-raise-task-outcomes, as: technique}
---
Give chat sessions one auto-memory folder per platform, shared by every thread and added to the allowed folders, while each thread keeps its own isolated workspace.

## Sources
- sources/repos/cyrusagents__cyrus.md: RunnerConfigBuilder.ts; the first design kept memory per thread and was reworked on user feedback (unmeasured)

## History
- 2026-11-17 b121: created from the Cyrus repo study
- 2026-11-17 f-b121: dropped, folded into the new idea share-memory-as-widely-as-users-expect as its Implementations line (verifier b121, log 16859)
