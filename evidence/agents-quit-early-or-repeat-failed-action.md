---
name: Agents' two main failures were quitting early and repeating a failed action
kind: finding
attached_to:
  - {to: score-process-from-the-log, as: evidence+}
---
In a failure taxonomy of agent runs on long tasks, the two main failures were abandoning the task too early and repeating an action that had already failed.

## Sources
- notes/items/arxiv-org-abs-2503-14499.md: METR time horizon paper, section 8 failure taxonomy; counts not given in the note

## History
- 2026-11-17 b79: created from the METR time horizon paper; both failures show in the log, not in the outcome alone
