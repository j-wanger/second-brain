---
name: Answer an unsupported tool call with a failure result
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
When the agent calls a tool the runtime does not support, return a tool failure response in the protocol and continue the session, so the agent is not left stalled waiting for a result.

## Sources
- sources/repos/openai__symphony.md: SPEC.md and codex/app_server.ex (unmeasured)

## History
- 2026-11-18 b147: created from the Symphony repo study
