---
status: dropped
dropped_why: "verifier b81, log 12362: more parallel tool calls inside one search subagent is not a sub-agent split; the numbers moved to bounded-read-only-search-subagent's Sources, where 8 parallel calls is the technique's setting"
name: More parallel calls per turn cut search turns
kind: finding
attached_to:
  - {to: fan-out-only-for-separable-work, as: evidence+}
---
Raising a search subagent's parallel tool calls per turn from 4 to 8 cut the turns it needed from 6 to 4 at similar retrieval quality.

## Sources
- notes/items/cognition-com-blog-swe-grep.md: internal unreleased eval; cannot be checked

## History
- 2026-11-17 b81: created from Cognition's SWE-grep post
- 2026-11-17 f-b81: dropped (verifier b81, log 12362: more parallel tool calls inside one search subagent is not a sub-agent split; the numbers moved to bounded-read-only-search-subagent's Sources, where 8 parallel calls is the technique's setting)
