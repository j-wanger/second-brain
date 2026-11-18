---
name: A memory never captures its own injected context back
aliases: [memory re-ingests memory, recursion prevention]
kind: principle
parent: null
hubs:
  - {hub: store-fills-with-the-wrong-things, role: primary}
relations: []
---
A memory that captures an agent's prompts and tool traffic must not store its own injected context back, or memory re-ingests memory. Mark what it injects so capture can recognize and drop it.

## Implementations
- sources/repos/thedotmack__claude-mem.md: injected memory context is wrapped in its own tag block, documented as system-level recursion prevention, so the capture path can tell it from new input (unmeasured)

## History
- 2026-11-18 f-b159: created (verifier b159, log 21181): the b159 store_gap said no idea states that a memory must not capture its own injected output, and PROCESS resolves such a gap as new, not as an attach to the nearest idea (dedupe-memory-at-write, which is about near-duplicate merges at save); strip-own-injections-before-storing re-attached here as its technique
