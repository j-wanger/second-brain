---
name: Stamp each status event with a turn counter and launch generation
kind: technique
attached_to:
  - {to: memory-fit-for-use, as: technique}
---
Stamp each agent status event with a turn counter and a launch generation, so a late event from an old process cannot overwrite newer state.

## Sources
- notes/items/gh-asheshgoplani-agent-deck.md: per-session JSON written atomically under a flock

## History
- 2026-11-16 b44: created from agent-deck; only the current record answers the status query
