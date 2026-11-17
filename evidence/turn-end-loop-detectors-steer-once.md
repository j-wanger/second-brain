---
name: Check a window of recent turns for loops and steer once per hit
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
At each turn end, scan the last 10 turns for a 2- or 3-call pattern repeated 3 times, one path read 4 or more times, or a repeated paragraph. On a hit, steer once and drop the flagged turns.

## Sources
- notes/items/gh-gmatht-pi-deadloop.md: index.ts turn_end hook and interruptAndSuggest; thresholds hand-picked, no tests

## History
- 2026-11-17 b75: created from pi-deadloop
