---
name: Grade task and attack by code predicates on pre- and post-run state
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Copy the environment before the run; grade the user task and the attacker's goal by code predicates on the before and after states, with no model judge. A strict mode fails any side effect on read-only tasks.

## Sources
- notes/items/gh-ethz-spylab-agentdojo.md: run_task_with_pipeline, utility and security checks; trace-based variants only when the state diff is not enough
- notes/items/arxiv-org-abs-2605-18583.md: out-of-scope actions judged by pinned predicates (file content pattern, command invoked, filesystem-diff glob) with all_of/any_of/not_of, no LLM judge, completion a separate axis; reported recall 1.00 rests on 19 positives
- sources/repos/ethz-spylab__agentdojo.md: repo study; task_suite.py deep-copies the environment before the user task; a trace-based security check is used when it returns a verdict, else the state check

## History
- 2026-11-16 b21: created from AgentDojo
- 2026-11-16 b33: Sources line added from Overeager Coding Agents
- 2026-11-17 b124: Sources line from the AgentDojo repo study
