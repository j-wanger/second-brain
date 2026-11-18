---
name: The approver must see exactly what will run
aliases: [approval round trip, approve the serialized call]
kind: principle
parent: guard-the-boundary-out-of-reach
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
relations: []
---
Applied to approving a tool call: the approver must see exactly what will run. Execute what is rebuilt from the approved form, and reject values that do not survive that round trip unchanged.

## Implementations
- sources/repos/UKGovernmentBEIS__inspect_ai.md: Inspect's approval design serializes the converted arguments as JSON for the approver, runs what is rebuilt from that JSON, and requires the JSON to serialize back to itself (design doc, unmeasured)
- sources/repos/agentclientprotocol__agent-client-protocol.md: clients should reveal or remove bidirectional, zero-width and tag characters in commands, paths, URLs, diffs and permission requests (spec rule, unmeasured)

## History
- 2026-11-17 b107: created from the Inspect repo study; guard-the-boundary-out-of-reach says where a check runs, not that it must see the exact action
- 2026-11-17 b111: refined with the Agent Client Protocol repo study; statement unchanged
