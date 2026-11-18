---
name: A pipeline gate step pauses for a person, and resume replays finished steps
kind: technique
attached_to:
  - {to: freeze-accepted-stages, as: technique}
---
Declare an agent pipeline as steps with a gate between assessment and code change, where a person approves or rejects to abort; the engine saves state after each step, and resume replays completed steps without re-running them.

## Sources
- sources/repos/github__spec-kit.md: workflows/bugfix/workflow.yml and workflows/ARCHITECTURE.md; read, not run

## History
- 2026-11-17 b128: created from the Spec Kit repo study
