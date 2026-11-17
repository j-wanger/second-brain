---
name: Never resend the same failure on the same commit
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Store a signature with each feedback message (check name, commit, status, URL, log tail) and never send the same signature twice, so a new message needs a new commit or a new log; review nudges stop after 3 attempts.

## Sources
- notes/items/gh-orchestratorinc-agent-orchestrator.md: one orchestrator; CI nudges have no cap
- sources/repos/OrchestratorInc__agent-orchestrator.md: later repo study; a per-key signature and attempt budget; a nudge the delivery guard suppressed is not marked delivered and re-fires; unmeasured

## History
- 2026-11-16 b14: created from Agent Orchestrator
- 2026-11-17 b101: Sources line from the agent-orchestrator repo study
