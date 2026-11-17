---
name: A merge-queue pilot lost its parallel gain to recovery round-trips
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
In one pilot, reaching a full check took about 11m34s with a merge-queue tool against 8m46s with plain git; a recovery hint named a removed flag, and the authors named recovery round-trips, not gate speed, as what to fix.

## Sources
- notes/items/gh-yongjip-mergetrain.md: mergetrain's 2048-game pilot report; one run, and the authors say so

## History
- 2026-11-17 b71: created from mergetrain
