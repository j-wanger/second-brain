---
name: Notify an agent whose read went stale instead of locking or aborting
kind: technique
attached_to:
  - {to: concurrent-agents-conflict-through-reads, as: technique}
---
When a write touches an object another agent already read, append one message to that agent's context naming the object and its new value; the agent judges whether a premise broke and patches only the affected steps.

## Sources
- notes/items/arxiv-org-abs-2606-15376.md: CoAgent Sec. 4.1; relies on the model judging relevance, which failed about 5% of the time

## History
- 2026-11-17 b75: created from CoAgent
