---
name: Check a window of recent turns for loops and steer once per hit
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
At each turn end, scan the last 10 turns for a 2- or 3-call pattern repeated 3 times, one path read 4 or more times, or a repeated paragraph. On a hit, steer once and drop the flagged turns.

## Sources
- notes/items/gh-gmatht-pi-deadloop.md: index.ts turn_end hook and interruptAndSuggest; thresholds hand-picked, no tests
- sources/repos/gmatht__pi-deadloop.md: the repo study: a 10-turn window checked from 4 turns; pattern lengths 2 and 3 repeated 3 times, reads of one file 4+ times, plus a search-spiral check; flagged turns pruned before one steer message

## History
- 2026-11-17 b75: created from pi-deadloop
- 2026-11-17 b128: Sources line from the pi-deadloop repo study
