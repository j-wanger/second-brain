---
name: Make repair tasks by corrupting a well-tested function
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Take a function in a real repository whose tests all pass and run fast, corrupt it (delete its body, plant a subtle bug, or break several linked functions), and ask the agent to make the tests pass again.

## Sources
- notes/items/arxiv-org-abs-2506-00172.md: Breakpoint Sec. 3; repos with 1,000+ stars and a suite under 60 s; difficulty set by corruption kind and count

## History
- 2026-11-16 b70: created from Breakpoint
