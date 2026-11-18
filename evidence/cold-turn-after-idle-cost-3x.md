---
name: A turn after a five-minute idle cost about 3.3 times a warm request
kind: finding
attached_to:
  - {to: warm-cache-only-when-it-pays, as: evidence+}
---
On one agent CLI the prompt cache lived 300 s; from 6,238 recorded turns, a turn started after five minutes idle paid about 3.3 times a warm request on its first call, growing with history size.

## Sources
- sources/repos/kirodotdev__KiroCrew.md: rfc-idle-compaction-before-cache-expiry.md; one host, nearly all turns on one model (others 15 turns); measured in credits, no cache token counts

## History
- 2026-11-18 b135: created from the KiroCrew repo study; sizes what a cache hit saves
