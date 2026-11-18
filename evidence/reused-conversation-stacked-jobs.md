---
name: Running every background job in one reused conversation broke it
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Running each memory-consolidation job as one more turn in one reused conversation stacked 40 to 63 jobs (7.7 to 11.5 MB) and broke consolidation; a fresh conversation per job cost p50 0.15 s against 1.48 s for a cold start.

## Sources
- sources/repos/kirodotdev__KiroCrew.md: rfc-consolidation-fresh-conversation.md; one dev host, 15 timing samples; RFC in progress

## History
- 2026-11-18 b135: created from the KiroCrew repo study
