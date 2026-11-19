---
name: An agent's plan opens top-down
aliases: [top-down plans]
kind: pattern
parent: null
theme: verification
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations: []
---
An agent's plan should open with its goal and structure before low-level decisions; a flat list of low-level decisions is unreadable as a plan.

## Implementations
- notes/items/mtlynch-io-why-are-coding-agents-so-dumb.md: a Codex plan was a flat list of low-level decisions with no top-down structure; the author asks for top-down plans as a default (anecdote)

## History
- 2026-11-17 f-b73: created (verifier b73, log 11241): the b73 none line's store_gap said no idea covers plan structure, which makes the outcome new
