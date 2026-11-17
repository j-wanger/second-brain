---
name: A completion hook decides whether a task may close
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
A hook fires when an agent marks a task done; exit code 2 blocks the completion and feeds stderr back to the model, so a check such as the test suite, not the agent's claim, closes the task.

## Sources
- notes/items/code-claude-com-docs-en-agent-teams.md: TaskCompleted hook; the docs' example runs npm test; a TeammateIdle hook likewise keeps a teammate working

## History
- 2026-11-17 b72: created from Claude Code agent teams docs
