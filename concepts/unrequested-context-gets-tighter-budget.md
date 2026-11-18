---
name: Context the agent did not ask for gets a tighter budget
aliases: [unprompted context budget, notification budget]
kind: pattern
parent: keep-loaded-context-small
hubs:
  - {hub: context-budget, role: primary}
relations: []
---
Applied to injected text: text the agent did not ask for, such as a background job's completion notice, gets a tighter size cap than a tool result it requested. The full text stays in a file it can read.

## Implementations
- sources/repos/letta-ai__letta-code.md: background shell completion notices are capped at 10_000 characters, below a requested bash result's 30_000; the full transcript stays in the output file (unmeasured)

## History
- 2026-11-18 b138: created from the Letta Code repo study; no idea separated injected context from requested results
- 2026-11-18 f-b138: made a child of keep-loaded-context-small (verifier b138, log 18883), its general case; the supports relation dropped and the statement says only what it adds
