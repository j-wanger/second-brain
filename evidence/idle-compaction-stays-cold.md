---
name: Compacting an idle chat before cache expiry did not make the next request warm
kind: finding
attached_to:
  - {to: warm-cache-only-when-it-pays, as: evidence+}
---
Compaction replaces the prompt prefix, so 99% of 251 first requests after one were cold; on the low cost bound idle compaction pays only above about 41% context, and 29% of returns came 255-300 s after idle.

## Sources
- sources/repos/kirodotdev__KiroCrew.md: compaction cost modelled with low and high bounds, never paying on the high bound; RFC in progress

## History
- 2026-11-18 b135: created from the KiroCrew repo study; a refresh pays only if the chance of return times the saving clears its cost
