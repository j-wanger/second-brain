---
name: A chained stage-and-commit swept in files the agent never saw
kind: finding
attached_to:
  - {to: see-the-set-before-a-sweeping-action, as: evidence+}
---
A chained stage-all and commit call never rendered the staged set and committed another session's files; a week earlier, the same model with the list in front of it excluded four foreign files.

## Sources
- sources/repos/tillmeier__claude-code-guardrails.md: docs/git-staging-safety.md; two incidents, not a controlled comparison

## History
- 2026-11-18 b159: created from the claude-code-guardrails repo study
