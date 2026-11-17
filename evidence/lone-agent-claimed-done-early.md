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
- notes/items/anthropic-com-engineering-effective-harnesses-for-long-running-agents.md: later sessions saw progress and declared the project done; the post says agents skew positive grading their own work (qualitative)
- notes/items/anthropic-com-engineering-harness-design-long-running-apps.md: reports the earlier post's finding that agents marked features done without end-to-end tests (qualitative)

## History
- 2026-11-16 b34: created from the self-driving codebases post
- 2026-11-16 b43: Sources line from Cursor's scaling-agents post; statement unchanged
- 2026-11-16 b49: Sources line from Anthropic's long-running harness post; statement unchanged
- 2026-11-16 b49: Sources line from Anthropic's harness-design post; statement unchanged
