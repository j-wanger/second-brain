---
name: "Bound the language servers an agent's tools start"
kind: technique
attached_to:
  - {to: bound-helper-process-footprint, as: technique}
---
Cap what helper language servers hold for an agent: at most 30 open files per server with least-recently-used eviction, idle files closed after 60 s, all servers stopped after 2 minutes without agent activity and restarted lazily.

## Sources
- sources/repos/prateekmedia__pi-hooks.md: lsp-core.ts MAX_OPEN_FILES and IDLE_TIMEOUT_MS, lsp.ts LSP_IDLE_SHUTDOWN_MS; unmeasured

## History
- 2026-11-18 b149: created from the pi-hooks repo study
- 2026-11-18 f-b149: verifier b149 (log 19951): moved from limits-outside-the-agent to the new idea bound-helper-process-footprint; statement unchanged
