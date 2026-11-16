---
name: Written rules map query complexity to subagent count, with a cap
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
Scale the number of subagents to the query's complexity by written rules (1, 2-3, 3-5, 5-10, hard cap 20), preferring fewer, more capable subagents.

## Sources
- notes/items/anthropic-com-engineering-multi-agent-research-system.md: subagent_count_guidelines; tuned for web research breadth

## History
- 2026-11-16 b41: created from Anthropic's multi-agent research system post
