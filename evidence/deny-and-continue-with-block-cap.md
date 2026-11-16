---
name: Return a block to the agent as a tool result, and hand back to a person after a block cap
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
A blocked action returns to the agent as a tool result telling it to find a safer path and not route around the block; after 3 blocks in a row, or 20 in a session, control returns to the human.

## Sources
- notes/items/anthropic-com-engineering-claude-code-auto-mode.md: thresholds not configurable and given no basis; the post and current docs disagree on headless behaviour

## History
- 2026-11-16 b41: created from the Claude Code auto mode post
