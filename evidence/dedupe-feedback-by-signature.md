---
name: Never resend the same failure on the same commit
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Store a signature with each feedback message (check name, commit, status, URL, log tail) and never send the same signature twice, so a new message needs a new commit or a new log; review nudges stop after 3 attempts.

## Sources
- notes/items/gh-orchestratorinc-agent-orchestrator.md: one orchestrator; CI nudges have no cap

## History
- 2026-11-16 b14: created from Agent Orchestrator
