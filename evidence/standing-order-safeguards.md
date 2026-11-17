---
name: Safeguards for a timer that wakes an agent
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
For a timer that wakes an agent on a changed check: advance the due time before running, take a silent baseline first, save state only after delivery, cap daily wakes, and skip concurrent ticks under a lock.

## Sources
- notes/items/gh-asheshgoplani-agent-deck.md: docs/orders.md; daily cap 6 by default; failed sends back off up to 30 min

## History
- 2026-11-16 b44: created from agent-deck; the wake budget is held by the timer, not the agent
