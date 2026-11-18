---
name: Cap the summarizer's input, with a share for older user messages
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Cap compaction's summarizer input (160,000 characters): newest messages verbatim in half, older user messages, which carry asks and corrections, in a quarter, oldest in a tenth. Mark each gap and tell the summarizer not to guess.

## Sources
- sources/repos/openclaw__openclaw.md: docs/concepts/compaction.md and compaction/utils.ts; the authors say summary latency and cost then follow the bound, not the session size (unmeasured)

## History
- 2026-11-18 b147: created from the OpenClaw repo study
