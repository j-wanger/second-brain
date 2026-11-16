---
name: Commit-based task locks were costly and left stale claims
kind: finding
attached_to:
  - {to: exceptions-retire-by-check, as: evidence+}
---
In the last 1,000 commits of a parallel-agent run, 477 were lock claims and 89 unlocks; thirteen locks with no owner or lease remained at the final commit.

## Sources
- notes/items/anthropic-com-engineering-building-c-compiler.md: the note's count over the claudes-c-compiler history; some locks probably abandoned (inferred)

## History
- 2026-11-16 b32: created from the C compiler post
