---
name: Measure a codebase by fresh agents re-implementing past commits
kind: technique
attached_to:
  - {to: code-structure-sets-agent-cost, as: technique}
---
Fresh agents re-implement seeded, redacted real past commits on the parent tree; record reads before first edit, cost, and code copied against the original commit, and run a control repository the same way.

## Sources
- sources/repos/perplexityai__SPACE.md: slop-score SKILL.md and references/method.md; roughly $2-7 per change on a large workspace

## History
- 2026-11-18 b148: created from the SPACE repo study
