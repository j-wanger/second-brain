---
name: Diff mutation kill sets at base and tip to find lost coverage
kind: technique
attached_to:
  - {to: selective-repair, as: technique}
---
When a change deletes tests, mutate the touched modules at base and at tip and diff the kill sets: a mutant killed at base but surviving at tip names lost coverage before review.

## Sources
- notes/items/testdouble-com-insights-keep-your-coding-agent-on-task-with-mutation-testing.md: the note's proposal for test-reduction work; its validation replay has not run

## History
- 2026-11-16 b54: created from Test Double's mutation-testing post
