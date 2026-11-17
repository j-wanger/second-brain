---
name: Messages to a busy agent wait until it is idle
aliases: [agent inbox, batched delivery at idle]
kind: pattern
parent: null
hubs:
  - {hub: missing-information, role: primary}
relations:
  - {to: single-writer-agents, type: overlaps, why: "shared: several agents working at once must not disrupt each other's work; differs: that one limits who changes the work, this one when messages between agents arrive"}
---
When agents running at once can message each other, hold a message for a busy agent and deliver it as one batch once it is idle, so agents do not interrupt each other mid-task.

## Implementations
- notes/items/gh-sisyphuslabs-dori-superagent.md: send() checks the target pane's state; a busy pane's messages queue in an inbox and flushInbox() delivers them as one batch when idle (unmeasured)

## History
- 2026-11-16 b47: created from the dori-superagent study; no idea covered when messages between concurrent agents are delivered; placed under missing-information, the closest hub
