---
name: Fan-out leaves generate but never score
kind: technique
attached_to:
  - {to: fan-out-only-for-separable-work, as: technique}
---
Fan-out leaves generate but never score: each is a read-only agent (Read, Grep, Glob) with at most 8 turns, at most 8 shards and 4 at once, no recursion, and a coverage receipt of planned against covered units.

## Sources
- sources/repos/wanshuiyin__Auto-claude-code-research-in-sleep.md: agents/aris-fanout-leaf.md, skills/shared-references/fan-out-pattern.md; unmeasured

## History
- 2026-11-18 b163: created from a second ARIS repo study; caps and a coverage receipt for read-only fan-out
