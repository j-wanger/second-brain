---
name: Check each producer-consumer arc on both sides and after merge
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
Freeze a dependency graph of producer-consumer arcs between agents' units before any run; give each arc upstream, downstream and integrated checker groups drawn from existing tests, and run them after every artifact, merge and accepted patch.

## Sources
- notes/items/arxiv-org-abs-2609-32662.md: AsynCodeBench, 52 hand-built, human-validated arcs over 19 tasks; the graph is the expensive part

## History
- 2026-11-16 b66: created from AsynCodeBench
