---
name: Only required review findings reach the worker
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
The reviewer may not run tests, builds or edits; each required change is its own inline comment and optional ideas go only in the summary. The worker receives only the inline comments and treats each as required.

## Sources
- notes/items/gh-orchestratorinc-agent-orchestrator.md: reviewer prompt in one orchestrator; read, not run

## History
- 2026-11-16 b14: created from Agent Orchestrator
