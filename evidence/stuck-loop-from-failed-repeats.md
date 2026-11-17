---
name: Flag a runaway tool loop from failed repeats in the transcript
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Flag a runaway tool loop from the transcript with no model calls: one exact tool call repeated with failures, or a 12-call window with many failures in few command classes.

## Sources
- notes/items/gh-kenn-io-agentsview.md: agentsview's deterministic session signals (read in code; not measured as a trigger)

## History
- 2026-11-16 b46: created from agentsview
