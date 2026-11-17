---
name: A bot stops refreshing a branch someone else committed to
kind: technique
attached_to:
  - {to: single-writer-agents, as: technique}
---
Before refreshing its branch, a bot lists the commit authors between base and branch; any author other than the bot blocks the refresh, and the bot warns instead of overwriting.

## Sources
- notes/items/gh-renovatebot-renovate.md: isBranchModified; author-based detection fails where bot and people share one identity (the note's inference)

## History
- 2026-11-16 b47: created from the Renovate rebaseWhen study
