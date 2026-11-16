---
name: Report dead-code candidates first, then cut behind a build gate
kind: technique
attached_to:
  - {to: selective-repair, as: technique}
---
Run dead-code removal in phases: scan, read history, write a mandatory report, cut interactively, then build; on a build failure restore the broken file, rebuild and record a false positive.

## Sources
- notes/items/yunjeongiya-github-io-posts-035-en.md: a six-phase agent slash command with parallel scan subagents
- notes/items/yunjeongiya-github-io-posts-035-en.md: a build is a weaker gate where a missing function fails only when a test loads its importer, as in JavaScript (inferred)

## History
- 2026-11-16 b40: created from the dead-code slash-command post
