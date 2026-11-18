---
name: Type why a turn ended
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Report why work ended as a typed reason, so a reader tells a limit (token cap, model-request cap) from refusal, cancellation and failure. Errors while aborting still report cancelled; failed work first marks its unfinished tool calls failed.

## Sources
- sources/repos/agentclientprotocol__agent-client-protocol.md: Agent Client Protocol v2 stop reasons and prompt lifecycle (spec rule, unmeasured)

## History
- 2026-11-17 b111: created from the Agent Client Protocol repo study
