---
name: Context the agent did not ask for gets a tighter budget
aliases: [unprompted context budget, notification budget]
kind: pattern
parent: keep-loaded-context-small
hubs:
  - {hub: context-budget, role: primary}
relations: []
status: dropped
demoted_to: unrequested-context-gets-tighter-budget
---
Applied to injected text: text the agent did not ask for, such as a background job's completion notice, gets a tighter size cap than a tool result it requested. The full text stays in a file it can read.

## Implementations
- sources/repos/letta-ai__letta-code.md: background shell completion notices are capped at 10_000 characters, below a requested bash result's 30_000; the full transcript stays in the output file (unmeasured)
- sources/repos/omnara-ai__omnara.md: output watches turn matching process lines into agent messages after a 2 second settle, at most every 10 seconds, at most 20 lines with a dropped count and 300 runes per line; full output stays pageable (unmeasured)

## History
- 2026-11-18 b138: created from the Letta Code repo study; no idea separated injected context from requested results
- 2026-11-18 b145: refined with the Omnara repo study; statement unchanged
- 2026-11-18 f-b138: made a child of keep-loaded-context-small (verifier b138, log 18883), its general case; the supports relation dropped and the statement says only what it adds
- 2026-11-18 c: demoted to technique unrequested-context-gets-tighter-budget on keep-loaded-context-small: 'Applied to injected text: ... gets a tighter size cap... the full text stays in a file' is one way to carry out 'whatever is loaded into context on every turn stays small'.
