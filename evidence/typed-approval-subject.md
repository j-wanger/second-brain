---
name: An approval request names its subject in typed fields
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
A permission request carries a typed subject (a command subject requires the exact command and an absolute cwd) and options of fixed kinds: allow_once, allow_always, reject_once, reject_always. Auto-approval never rests on title, description or option name.

## Sources
- notes/items/gh-agentclientprotocol-agent-client-protocol.md: v2 permission RFD, draft; a request whose subject is absent or unknown is not auto-approved
- sources/repos/agentclientprotocol__agent-client-protocol.md: v1 schema; permission options are allow once, allow always, reject once and reject always, and clients may answer from user settings

## History
- 2026-11-17 b72: created from the Agent Client Protocol spec
- 2026-11-17 b111: Sources line from the Agent Client Protocol repo study; statement unchanged
