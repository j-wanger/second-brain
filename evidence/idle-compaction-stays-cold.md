---
name: Compacting an idle chat before cache expiry did not make the next request warm
kind: finding
attached_to:
  - {to: warm-cache-only-when-it-pays, as: evidence+}
---
Compaction replaces the prompt prefix, so 99% of 251 first requests after one were cold; on the low cost bound it pays only above about 41% context; of 4,191 returns after 255 s or more, 29% came before 300 s.

## Sources
- sources/repos/kirodotdev__KiroCrew.md: compaction cost modelled with low and high bounds, never paying on the high bound; RFC in progress

## History
- 2026-11-18 b135: created from the KiroCrew repo study; a refresh pays only if the chance of return times the saving clears its cost
- 2026-11-18 f-b135: statement reworded (verifier b135, log 18619): the 29% is of returns after 255 s or more, not of all returns
