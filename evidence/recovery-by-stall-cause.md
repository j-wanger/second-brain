---
name: Pick an agent's recovery by what stalled it
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Grade recovery per agent by cause: a heartbeat older than 120 seconds or an error or idle state gets a full restart, while low remaining context (default 20%) gets a cheap context clear instead.

## Sources
- sources/repos/Dicklesworthstone__claude_code_agent_farm.md: claude_code_agent_farm.py; unmeasured

## History
- 2026-11-17 b91: created from the claude_code_agent_farm repository
