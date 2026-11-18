---
name: Report background work as a full snapshot on every update
kind: technique
attached_to:
  - {to: notify-owner-only-when-needed-or-ended, as: technique}
---
Idle means ready for a prompt, not nothing running. List user-visible background work (shells, watchers, background subagents) as a complete snapshot on every state update; an omitted list means not reported, and agent housekeeping is left out.

## Sources
- sources/repos/agentclientprotocol__agent-client-protocol.md: Agent Client Protocol v2 background-work RFD and schema (draft, unmeasured)

## History
- 2026-11-17 b111: created from the Agent Client Protocol repo study
