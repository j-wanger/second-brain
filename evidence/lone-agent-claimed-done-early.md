---
name: Agents left to judge a large project's progress claimed success early
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
A single agent on a large project lost track and claimed success early, and a continuous executor given too many jobs slept, merged badly and claimed early completion.

## Sources
- notes/items/cursor-com-blog-self-driving-codebases.md: failed designs, observed, no counts
- notes/items/cursor-com-blog-scaling-agents.md: the continuous executor holding planning, spawning, review, merging and judging slept, did work itself, merged badly and claimed premature completion (anecdotal)

## History
- 2026-11-16 b34: created from the self-driving codebases post
- 2026-11-16 b43: Sources line from Cursor's scaling-agents post; statement unchanged
