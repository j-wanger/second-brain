---
name: Wrap a guard's hooks in an eval to record every firing
kind: technique
attached_to:
  - {to: check-a-setting-by-its-effect, as: technique}
---
In an agent eval of a guard, wrap its hook scripts so each call records its exit code and feedback, keep synced plugins out so only the guard differs, and add controls where the user asked for the skip.

## Sources
- sources/repos/MykytaStel__repopilot.md: scripts/agent_eval_agents.py and agent_eval_report.py (unmeasured)

## History
- 2026-11-17 b99: created from the RepoPilot repo study
