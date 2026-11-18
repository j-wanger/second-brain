---
name: A tracing hook shipped full turn content past the redactor
kind: finding
attached_to:
  - {to: keep-private-values-out-of-context, as: evidence+}
---
Tracing an agent through a stop hook sent whole turns, tool output included, past the redactor (76 MB after a day); the CLI's own traces with content off gave about 19 observations and 40 KB a turn (0.56 MB).

## Sources
- sources/repos/enes-alatas__spool.md: a spike on one loop, Langfuse 4.71.0 and Claude Code 2.1.316, whose trace exporter ignored HTTP(S)_PROXY

## History
- 2026-11-17 b123: created from the spool repo study
