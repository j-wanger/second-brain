---
name: A parent agent halts and resumes on its child's result
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
An orchestrating agent creates sub-tasks one at a time and halts; code resumes the parent with the child's result when the child completes, not on a timer.

## Sources
- notes/items/gh-cyrusagents-cyrus.md: prompts/orchestrator.md and AgentSessionManager.ts; benefit over a timer unmeasured

## History
- 2026-11-16 b45: created from the Cyrus study
