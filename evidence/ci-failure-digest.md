---
name: Send each failed check to the agent as a bounded digest
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Route a CI failure back to the owning agent as a digest of each failed check's name, status, URL and sanitized log tail, telling it not to re-fetch; queue one message per condition so CI failures never hide review comments.

## Sources
- notes/items/gh-orchestratorinc-agent-orchestrator.md: one orchestrator's feedback routing; no eval or ablation shows it improves fix rates
- sources/repos/OrchestratorInc__agent-orchestrator.md: later repo study; the message says to use the log tail and URL first and fetch full logs only if needed; unmeasured

## History
- 2026-11-16 b14: created from Agent Orchestrator
- 2026-11-17 b101: Sources line from the agent-orchestrator repo study
