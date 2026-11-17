---
name: In one harness a turn-end check can only become next-turn text
kind: finding
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: evidence+}
---
In one agent harness the turn-end event has no result type, so a turn-end check cannot block; the guard stores the deny and appends it to the system prompt at the next turn's start.

## Sources
- notes/items/gh-failproofai-failproofai.md: pi-extension/index.ts; checked on pi 1.4.0

## History
- 2026-11-16 b45: created from the failproofai study
