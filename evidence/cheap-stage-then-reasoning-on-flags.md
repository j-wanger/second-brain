---
name: A one-token stage that errs toward blocking, then reasoning only on flagged actions
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
Run a cheap one-token yes/no judge told to err toward blocking; only actions it flags go to a second stage with the same prompt plus an instruction to reason step by step, so the shared prefix mostly hits cache.

## Sources
- notes/items/anthropic-com-engineering-claude-code-auto-mode.md: two-stage transcript classifier; stage 2 cut false positives about 20-fold but nearly tripled misses (the note's reading of the post's rates)

## History
- 2026-11-16 b41: created from the Claude Code auto mode post
