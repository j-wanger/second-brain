---
name: Rate a task with an auditor agent in a container without the answers
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Rate repository-state features with an auditor agent that has shell and Python tools (240 s timeout, 100-message limit) inside the task's image, which holds only the repository at the base commit, not tests or gold patches.

## Sources
- sources/repos/dariakryvosheieva__agent-psychometrics.md: auditor_agent/inspect_tasks.py and AGENT_NOTES.md (unmeasured)

## History
- 2026-11-17 b121: created from the agent-psychometrics repo study
