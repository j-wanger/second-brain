---
name: Tell the agent at session start whether tests already fail
kind: technique
attached_to:
  - {to: tell-agent-pre-existing-failures, as: technique}
---
At session start, run the test suite and inject one status line, tests green or tests RED before your changes, plus a 20-line log tail, so the agent knows which failures predate its work.

## Sources
- notes/items/gh-antoga-agents-contract.md: scripts/session-start.sh on startup and resume; fixed log paths collide across concurrent sessions (the note's caution)

## History
- 2026-11-17 b73: created from the agents-contract repo study
- 2026-11-17 f-b73: verifier b73 (log 11203): attached to the new idea tell-agent-pre-existing-failures instead of grade-by-world-evidence, which is about grading, not informing the agent; statement unchanged
