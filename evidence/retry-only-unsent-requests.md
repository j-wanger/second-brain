---
name: Auto-retry only requests that may never have arrived
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Retry automatically only transport errors, where the request may never have reached the provider, so a replay cannot double-execute work.

## Sources
- notes/items/gh-alexparamonov-pi-subagents-lite.md: stream-retry; read, not run
- sources/repos/AlexParamonov__pi-subagents-lite.md: second note on the same repo: socket reset, EOF and stream parse errors are retried, plus one often-transient quota message

## History
- 2026-11-16 b36: created from pi-subagents-lite
- 2026-11-17 b87: refined with a second pi-subagents-lite note; statement unchanged
