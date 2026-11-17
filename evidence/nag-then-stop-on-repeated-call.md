---
name: Nag on a repeated tool call, then stop, instead of a fixed turn cap
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Set no fixed turn cap; when the agent repeats a tool call verbatim, nag in-band, stop after six repeat turns, and record a termination reason on every stop.

## Sources
- notes/items/arxiv-org-abs-2610-21914.md: src/lib/agent_session.py in the replication package

## History
- 2026-11-16 b64: created from the pre-registered CodeHealth token-cost study
