---
name: Never extract recalled memory as a new memory
kind: technique
attached_to:
  - {to: write-provenance-gate, as: technique}
---
Mark content injected from memory so it is never extracted as a new memory, and let cron, heartbeat and sub-agent sessions produce no durable memory candidates, so a recalled fact stays one fact.

## Sources
- sources/repos/openclaw__openclaw.md: docs/concepts/memory-architecture.md (unmeasured)

## History
- 2026-11-18 b147: created from the OpenClaw repo study
