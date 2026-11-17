---
name: Equal agents sharing a locked state file ran at the speed of a few
status: dropped
kind: finding
attached_to:
  - {to: single-writer-agents, as: evidence+}
---
Equal agents coordinating through one shared, locked state file held locks too long, so 20 agents ran at the speed of 1 to 3.

## Sources
- notes/items/cursor-com-blog-self-driving-codebases.md: first failed design; vendor post
- notes/items/cursor-com-blog-scaling-agents.md: the earlier post: agents held locks too long, forgot to release them or wrote without them; 20 agents ran at the throughput of 1 to 3 (anecdotal)

## History
- 2026-11-16 b34: created from the self-driving codebases post
- 2026-11-16 f-b34: dropped (verifier b34, log 4613): lock contention on a coordination file is a throughput failure, not conflicting choices in the work, so it does not support single-writer-agents; no idea covers coordination through shared state
- 2026-11-16 b43: Sources line from Cursor's scaling-agents post; statement unchanged
