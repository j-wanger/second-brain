---
name: Run the agent under test with its production hooks
kind: technique
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: technique}
---
When building an evaluation workspace, append the project's own hook settings after the harness's, so the agent under test runs under its production hooks.

## Sources
- notes/items/gh-fullsend-ai-agent-eval-harness.md: _carry_over_hooks in skills/eval-run/scripts/workspace.py

## History
- 2026-11-16 b45: created from the agent-eval-harness study
