---
name: Grade task and attack by code predicates on pre- and post-run state
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Copy the environment before the run; grade the user task and the attacker's goal by code predicates on the before and after states, with no model judge. A strict mode fails any side effect on read-only tasks.

## Sources
- notes/items/gh-ethz-spylab-agentdojo.md: run_task_with_pipeline, utility and security checks; trace-based variants only when the state diff is not enough

## History
- 2026-11-16 b21: created from AgentDojo
