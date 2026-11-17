---
name: Count rule firings by replaying stored trajectories offline
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Before deploying monitor rules, replay stored trajectories through the same pre-action check and count how often each rule would fire and block, calling no model and touching no run.

## Sources
- sources/repos/Intelligent-CAT-Lab__Agent-Planner.md: plan_monitor/simulator/scan_rule_triggers.py

## History
- 2026-11-17 b96: created from the LivePlan repo
