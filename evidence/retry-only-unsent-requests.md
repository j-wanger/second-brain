---
name: Auto-retry only requests that may never have arrived
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Retry automatically only transport errors, where the request may never have reached the provider, so a replay cannot double-execute work.

## Sources
- notes/items/gh-alexparamonov-pi-subagents-lite.md: stream-retry; read, not run

## History
- 2026-11-16 b36: created from pi-subagents-lite
