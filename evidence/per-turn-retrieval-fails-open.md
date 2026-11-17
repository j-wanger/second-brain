---
name: Per-turn memory retrieval runs under a timeout that fails open
kind: technique
attached_to:
  - {to: memory-timing-schedule, as: technique}
---
Run the every-turn memory step under a hard 1500 ms timeout that fails open, so a slow memory store never breaks a turn.

## Sources
- notes/items/gh-garrytan-gbrain.md: retrieval reflex; unmeasured

## History
- 2026-11-16 b60: created from gbrain
