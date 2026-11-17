---
name: Shrink a failing generated input to a replayable counterexample
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
When a generated input fails, shrink it greedily to a small counterexample and report a seed plus shrink path that replays the failure exactly, so a random test that fails once fails again on demand.

## Sources
- notes/items/gh-dubzzz-fast-check.md: fast-check's runner restarts shrinking from each smaller failing value; seed and path in Parameters.ts replay it

## History
- 2026-11-16 b57: created from fast-check
