---
name: Conflicting checks drove a repair loop
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
One rule failed 375 of 465 deliveries, and 333 of the repairs ping-ponged against two other rules: checks that conflict can keep a repair loop going without fixing anything.

## Sources
- notes/items/gh-yujunzhou-tellonce.md: a dated code comment; the shallow clone has no history to confirm it

## History
- 2026-11-16 b47: created from the tellonce repository study
