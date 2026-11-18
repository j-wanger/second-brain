---
name: Context the agent did not ask for gets a tighter budget
aliases: [unprompted context budget, notification budget]
kind: pattern
parent: null
hubs:
  - {hub: context-budget, role: primary}
relations:
  - {to: keep-loaded-context-small, type: supports, why: "both limit what enters context unasked; this one sizes injected text, such as notices, below results the agent requested"}
---
Text injected into the agent's context unprompted, such as a background job's completion notice, gets a tighter size budget than a tool result the agent asked for. The full text stays in a file it can read.

## Implementations
- sources/repos/letta-ai__letta-code.md: background shell completion notices are capped at 10_000 characters, below a requested bash result's 30_000; the full transcript stays in the output file (unmeasured)

## History
- 2026-11-18 b138: created from the Letta Code repo study; no idea separated injected context from requested results
