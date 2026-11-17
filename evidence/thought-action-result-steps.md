---
name: Normalize agent logs into Thought, Action and Result steps
kind: technique
attached_to:
  - {to: error-analysis-before-evaluators, as: technique}
---
Convert each agent's log into a flat list of steps: the thought from assistant text, the action from tool calls, and the result paired by tool-call id or the next observation; then count steps per run.

## Sources
- notes/items/arxiv-org-abs-2511-00197.md: per-agent parsers, Table 2

## History
- 2026-11-17 b74: created from the trajectory study (2511.00197)
