---
name: Never extract recalled memory as a new memory
kind: technique
attached_to:
  - {to: write-provenance-gate, as: technique}
---
Mark content injected from memory so it is never extracted as a new memory, and let cron, heartbeat and sub-agent sessions produce no durable memory candidates, so a recalled fact stays one fact.

## Sources
- sources/repos/openclaw__openclaw.md: docs/concepts/memory-architecture.md (unmeasured)
- sources/repos/thedotmack__claude-mem.md: src/utils/tag-stripping.ts: injected memory context sits in its own tag block and, with harness wrappers and user-marked private spans, is stripped before a capture is stored; a tag is removed only when a real closing tag exists (unmeasured)

## History
- 2026-11-18 b147: created from the OpenClaw repo study
- 2026-11-18 f-fix-b163: Sources line from the claude-mem repo study (verifier fix-b163, logs 21927, 21928): strip-own-injections-before-storing merged in and the dropped memory-never-recaptures-its-own-output's line moved here
