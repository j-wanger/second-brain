---
name: Whole-graph reachability found more dead code than per-symbol checks
kind: finding
attached_to:
  - {to: completeness-query-before-work, as: evidence+}
---
In Meta's dead-code system, whole-graph reachability removed nearly 50% more dead code than checking each symbol for references on its own.

## Sources
- notes/items/testing-googleblog-com-2023-04-sensenmann-code-deletion-at-scale-html.md: the note's summary of SCARF; method of the comparison not given in the note

## History
- 2026-11-16 b40: created from Google's Sensenmann post
