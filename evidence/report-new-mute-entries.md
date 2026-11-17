---
name: A checker reports new entries in its own mute list
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
A checker reports every new entry a change adds to its own mute or allow list, so the change cannot silence the review of itself.

## Sources
- notes/items/gh-mykytastel-repopilot.md: RepoPilot's acknowledgement module (read in code; unmeasured)

## History
- 2026-11-16 b46: created from RepoPilot
