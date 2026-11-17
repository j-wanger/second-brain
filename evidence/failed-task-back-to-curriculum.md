---
name: After a fixed number of failed rounds, return the task to the queue
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
After 4 failed rounds, mark the task failed and return it to the task proposer, and undo the world changes the attempt made.

## Sources
- notes/items/arxiv-org-abs-2305-16291.md: voyager.py; placed blocks given back on failure

## History
- 2026-11-16 b49: created from Voyager
