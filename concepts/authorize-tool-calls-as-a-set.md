---
name: Authorize a batch of tool calls as a set
aliases: [batch gate, jointly inadmissible actions]
kind: principle
parent: null
theme: agent-boundaries
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
relations:
  - {to: lethal-trifecta, type: overlaps, why: "shared: harm comes from a combination of capabilities each allowed alone; differs: that one is about an agent's standing capabilities, this one checks the calls of one batch together"}
---
Tool calls each allowed on their own can be jointly harmful, such as a read and a send that together exfiltrate, or budgets that sum past a limit. Authorize a batch of calls as one set, not call by call.

## Implementations
- sources/repos/eous__turnstone-memory.md: a harness hypothesis document proposes a batch gate that authorizes the set atomically, beside narrow-only learned checks (unmeasured)
- sources/repos/invariantlabs-ai__invariant.md: declarative rules over the whole trace, such as an inbox read followed by an email to an unknown address, raise on the sequence rather than on any one message (unmeasured)

## History
- 2026-11-17 b123: created from the turnstone-memory repo study; no idea covered checking calls jointly rather than one at a time
- 2026-11-17 f-b123: resolved as partial, overlaps relation mirrored on lethal-trifecta; the delegation-attenuation clause moved off this line to delegation-only-attenuates (verifier b123, log 17184); statement unchanged
- 2026-11-17 b132: refined with the Invariant Guardrails repository; ordering-as-flow-over-approximation and report-only-violations-touching-pending (techniques) attached; statement unchanged
