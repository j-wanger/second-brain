---
name: Unlock each context field after a count of completed tasks
kind: technique
attached_to:
  - {to: memory-timing-schedule, as: technique}
---
Add each observation field to a task-proposal prompt only after a set number of completed tasks for that field, such as 15 for context, then include it at random with probability 0.8.

## Sources
- sources/repos/MineDojo__Voyager.md: agents/curriculum.py warm_up (unmeasured)

## History
- 2026-11-17 b99: created from the Voyager repo study
