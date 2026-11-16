---
name: Equal agents sharing a locked state file ran at the speed of a few
kind: finding
attached_to:
  - {to: single-writer-agents, as: evidence+}
---
Equal agents coordinating through one shared, locked state file held locks too long, so 20 agents ran at the speed of 1 to 3.

## Sources
- notes/items/cursor-com-blog-self-driving-codebases.md: first failed design; vendor post

## History
- 2026-11-16 b34: created from the self-driving codebases post
