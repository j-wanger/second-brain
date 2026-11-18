---
name: Write sandbox denials as instructions to the agent
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Answer a blocked request with a readable 403, not a reset, whose default text addresses the agent, names the host and tells it to ask the user to allow it; a JSON mode returns a stable code, message and domain.

## Sources
- sources/repos/superradcompany__microsandbox.md: crates/network/lib/engine/http_deny.rs; deny messages are configurable (unmeasured)

## History
- 2026-11-18 b158: created from the microsandbox repo study
