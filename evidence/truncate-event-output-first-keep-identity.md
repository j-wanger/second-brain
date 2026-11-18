---
name: Truncate oversized events output-first, never identity fields
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
Truncate a tool-call event over 1_000_000 bytes before delivery: output first, then the longest argument strings, never identity fields or file paths, recording the truncated fields and original size on the event.

## Sources
- sources/repos/open-inspect__background-agents.md: packages/sandbox-runtime/src/sandbox_runtime/event_size.py; if identity and paths alone do not fit, the event is not sent (unmeasured)

## History
- 2026-11-18 b146: created from the Open-Inspect repo study
