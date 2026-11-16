---
name: Resolve each path an instruction file names, and suggest the renamed one
kind: technique
attached_to:
  - {to: hand-notes-hold-what-rarely-changes, as: technique}
---
Resolve every path an agent instruction file mentions against the repository; on a miss, suggest a fix from git rename history first, then by edit distance, and offer to rewrite it.

## Sources
- notes/items/gh-yawlabs-ctxlint.md: checks/paths.ts; path tokens must contain a slash, so differently written paths are invisible to it

## History
- 2026-11-16 b39: created from ctxlint
