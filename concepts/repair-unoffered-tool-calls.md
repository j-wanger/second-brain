---
name: Repair tool calls the harness never offered before the next model call
aliases: [hallucinated tool calls, invalid message history]
kind: pattern
parent: null
hubs:
  - {hub: agent-misuses-its-tools, role: primary}
relations:
  - {to: tool-interface-is-context, type: overlaps, why: "shared: what the model sees of its tools shapes the calls it makes; differs: this one repairs a call to a tool that was never offered, after the fact"}
---
A model can emit a call to a tool the harness never configured, which gets no result and leaves the message history invalid for the next request. Rewrite such a call into one the harness can handle before continuing.

## Implementations
- sources/repos/Arize-ai__phoenix.md: a model-response hook turns hallucinated provider-native tool calls that are not configured and have no result into ordinary function tool calls (unmeasured)

## History
- 2026-11-17 b88: created from the Phoenix repo; no idea covered calls to unoffered tools left in history
