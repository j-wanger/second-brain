---
name: Give a search subagent a small fixed budget and read-only tools
kind: technique
attached_to:
  - {to: fan-out-only-for-separable-work, as: technique}
---
Give a retrieval subagent a fixed small budget, up to 8 parallel tool calls per turn and at most 4 turns (3 explore, 1 answer), and only read-only tools: grep, glob and read.

## Sources
- notes/items/cognition-com-blog-swe-grep.md: SWE-grep's Fast Context subagent; tools chosen for safety and Windows support
- notes/items/cognition-com-blog-swe-grep.md: going from 4 to 8 parallel calls per turn cut needed turns from 6 to 4 at similar quality (internal unreleased eval)

## History
- 2026-11-17 b81: created from Cognition's SWE-grep post
- 2026-11-17 f-b81: Sources line from SWE-grep's parallel-call result (verifier b81, log 12362)
