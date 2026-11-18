---
name: Resume a run all or nothing on matching inputs
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Reuse an interrupted run's checkpoints only if input, rule and repository hashes all match; any mismatch rejects the whole resume, and so does a provider or model that changed implicitly through config or environment.

## Sources
- sources/repos/alibaba__open-code-review.md: session/resume_identity.go; mixed results would leave no field telling the two inputs apart

## History
- 2026-11-17 b112: created from the open-code-review repo study
