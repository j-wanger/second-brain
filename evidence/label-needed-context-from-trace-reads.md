---
name: Label the context a task needs from files the agent read
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
Rerun each task with an agent, map the files it read with cat, grep, head and sed onto code chunks, and keep or drop each chunk by votes from several models.

## Sources
- notes/items/arxiv-org-abs-2606-11864.md: App. E; vote rule and loop budget not stated; labels drawn from one agent's reads favour that agent

## History
- 2026-11-16 b58: created from CORE-Bench (arXiv 2606.11864)
