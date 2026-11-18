---
name: Retry a clean exit soon and a failure with capped backoff
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Pick the retry delay by how the run ended: after a clean exit, check for continuation after a fixed 1000 ms; after a failure, wait min(10000 * 2^(attempt - 1) ms, a cap), 300000 ms by default.

## Sources
- sources/repos/openai__symphony.md: SPEC.md and orchestrator.ex (unmeasured)

## History
- 2026-11-18 b147: created from the Symphony repo study
