---
name: A blocked action leaves only the monitor's message in history
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Check a proposed action before it runs; when a blocking rule fires, skip the action, roll back the monitor's state, and drop the agent's turn from history, leaving only the monitor's message as a user turn.

## Sources
- sources/repos/Intelligent-CAT-Lab__Agent-Planner.md: plan_monitor/monitor.py reverts the tentative graph update; monitor_agents.py keeps the assistant action out of history; violation counts survive the rollback

## History
- 2026-11-17 b96: created from the LivePlan repo
