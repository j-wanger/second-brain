---
name: Label environment-caused failures and leave them out of comparisons
kind: technique
attached_to:
  - {to: separate-environment-faults, as: technique}
---
Label each failed run for whether the environment was at fault, and exclude those runs from paired comparisons instead of counting them as losses. Grep for known errors first; use a model check only if grep misses real cases.

## Sources
- notes/items/gh-meridianlabs-ai-inspect-scout.md: proposed by the note (grep for ENOSPC, docker, a missing task path); not run
- notes/items/gh-vercel-labs-durable-harness.md: published numbers run with crash drills off, and rounds touched by cold starts, stalls or recoveries are flagged and excluded

## History
- 2026-11-16 b22: created from Inspect Scout
- 2026-11-17 b69: attached vercel-labs/durable-harness
- 2026-11-19 b169: moved from verbal-reflection-on-failure to separate-environment-faults (consolidation): member of the new idea separate-environment-faults
