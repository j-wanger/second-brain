---
name: Judge test deletions cumulatively against stored coverage floors
kind: technique
attached_to:
  - {to: selective-repair, as: technique}
---
Judge test deletions cumulatively, not one at a time; store raw covered and total counters, derive per-package floors from them, and have the checker fail closed when a count is missing.

## Sources
- notes/items/gh-open-inspect-background-agents.md: scripts/coverage-baseline.json, coverage-policy.ts (40 lines), check-coverage.mjs (51 lines)

## History
- 2026-11-16 b37: created from Open-Inspect background agents
