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
- sources/repos/VectorSpaceLab__AgentSWE.md: the judge client retries only connect timeouts and HTTP 429, 502, 503 or 504, and never resamples after a read timeout, since the server may already have completed

## History
- 2026-11-16 b36: created from pi-subagents-lite
- 2026-11-17 b87: refined with a second pi-subagents-lite note; statement unchanged
- 2026-11-17 b108: Sources line from the AgentSWE repo
