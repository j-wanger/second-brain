---
name: Check a saved agent session before resuming it
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Before resuming an agent session saved as a CI artifact, require exactly one root session, a well-formed session id, and a recorded working directory equal to the trusted workspace; otherwise fail the job.

## Sources
- sources/repos/astral-sh__uv.md: update-issue-context.yml; unmeasured

## History
- 2026-11-17 b115: created from the uv repo study
