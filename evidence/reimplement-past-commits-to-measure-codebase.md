---
name: Measure a codebase by fresh agents re-implementing past commits
kind: technique
attached_to:
  - {to: code-structure-sets-agent-cost, as: technique}
---
Fresh agents re-implement seeded, redacted real past commits on the parent tree; record reads before first edit, cost, and code copied against the original commit, and run a control repository the same way.

## Sources
- sources/repos/perplexityai__SPACE.md: slop-score SKILL.md and references/method.md

## History
- 2026-11-18 b148: created from the SPACE repo study
- 2026-11-18 f-b148: verifier b148 (log 19874): the rough $2-7 per change cost taken off the Sources line (owner ruling 2026-11-17: a technique's cost is its own finding; a rough estimate is dropped); statement unchanged
