---
name: "Checkpoint progress at milestones, read it on resume"
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
aliases: [milestone commit, handoff file, progress summary]
---
The agent writes at its own milestones a short entry: why this line of work exists, progress so far, what this step added. On resume it reads that entry first.

## Sources
- notes/items/arxiv-org-abs-2508-00031.md: GCC COMMIT writes purpose, rolling progress summary and contribution, then a git commit; CONTEXT read is mandatory on resume

## History
- 2026-11-15 b2: created from GCC, partial overlap with memory-pressure-warning
- 2026-11-15 s1: placed under new parent persist-state-before-context-loss; overlap with memory-pressure-warning dropped (shared part is the parent); project content moved to consumption layer
- 2026-11-16 s2: moved from concepts/ to evidence/ as a technique attached to persist-state-before-context-loss (hub review v2, signed off); hub links and concept relations dropped
