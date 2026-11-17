---
name: Whole-graph reachability found more dead code than per-symbol checks
status: dropped
kind: finding
attached_to:
  - {to: completeness-query-before-work, as: evidence+}
---
In Meta's dead-code system, whole-graph reachability removed nearly 50% more dead code than checking each symbol for references on its own.

## Sources
- notes/items/testing-googleblog-com-2023-04-sensenmann-code-deletion-at-scale-html.md: the note's summary of SCARF; method of the comparison not given in the note

## History
- 2026-11-16 b40: created from Google's Sensenmann post
- 2026-11-16 f-b40: dropped (verifier b40, log 5781): completeness-query-before-work is about a done-query written into a task, not reachability; no idea covers finding removable code by whole-graph reachability (store_gap)
